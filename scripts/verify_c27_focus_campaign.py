#!/usr/bin/env python3
"""C27 acceptance gate — the no-avoidance check for the BingX successor campaign.

Prints exactly one authoritative line:
  C27 ACCEPTANCE: PASS     -> prereg + all arm/venue/fold cells + full inference
                              floors + B30 determinism anchor + B31-consistent
                              consolidated verdict, all on real BingX data
  C27 ACCEPTANCE: PENDING  -> prerequisites OK (or acquisition/compute incomplete);
                              lists what is missing
  C27 ACCEPTANCE: FAIL     -> prereg missing/drift, signal-path/intrabar drift,
                              anchor mismatch, draw-floor violation, smoke artifacts,
                              missing recorded taker bps, or an inconsistent verdict

PENDING is NOT done: per the handoff no-avoidance rule, PENDING means the session
must execute the heavy path/funding battery (3 arms x 1 venue x 3 folds at
20k/20k/2k/2k) until this gate prints PASS. C27 is blocked on C26 ACCEPTANCE: PASS
(no C27 cell may run first) and on the BingX acquisition/pre-compute change-set.

Exit codes: PASS/PENDING -> 0, FAIL -> 1.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

REPO = Path(__file__).resolve().parents[1]
STATE = REPO / "research_state"
TS = "20261217T034500Z"

VENUES = ["bingx"]
FOLD_IDS = ["2024PARTIAL", "2025", "2026YTD"]
ARMS = ["path_base", "cost_taker_funding", "path_intrabar_combined"]
PRIMARY_ARM = "cost_taker_funding"
FIDELITY_ARM = "path_base"

VALID_VERDICTS = {"C27_REOPENS_C1_C26", "C27_NO_GO_ROBUST_TO_VENUE", "C27_UNDERPOWERED"}
ANCHOR_TOKEN = "PATH_ANCHOR_REPRODUCED"

DRAW_FLOORS = {
    "episode_block_bootstrap_draws": 20000,
    "permutation_draws": 20000,
    "placebo_portfolio_runs": 2000,
}

def _resolve_bingx_cache_dir() -> Path:
    """Resolve the acquired BingX cache by its resolved window (2024 retention start)."""
    matches = sorted((STATE / "cache").glob("bingx_1h_*_20260928"))
    for cand in reversed(matches):
        if (cand / "provenance.json").exists():
            return cand
    return REPO / "research_state/cache/bingx_1h_20240101_20260928"


BINGX_CACHE_DIR = _resolve_bingx_cache_dir()
BINGX_UNIVERSE_PATH = REPO / "research_state/universe_bingx_verified.json"
REFERENCE_PX = 60000.0

# Frozen signal path = C27 pre-registered sentinel (drift-checked).
FROZEN_SIGNAL_PATH = {
    "use_rsi_trigger": True,
    "rsi_period": 21,
    "rsi_threshold": 20.0,
    "target_pct": 9.0,
    "rebound_short_target_pct": 9.0,
    "rebound_short_time_exit_bars": 48,
    "rebound_short_stop_pct": 40.0,
    "enable_rebound_short": True,
    "enable_eth_hedge": True,
    "enable_volume_based_sizing": True,
    "position_size_pct_of_daily_volume": 1.25,
    "min_daily_volume_usd": 5000000.0,
    "gross_cap_pct": 120.0,
    "entry_spec_literal_next_open": True,
    "seed": 20261201,
    "time_exit_max_bars": 50,
    "liquidation_maint_margin_pct": 14.0,
    "liquidation_buffer_pct": 1.0,
    "liquidation_distance_pct": 15.0,
}


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _load(path: Path) -> Dict[str, Any]:
    return json.loads(path.read_text())


def _resolve_folds() -> Dict[str, Dict[str, str]]:
    """Resolve folds from the BingX provenance; the 2024PARTIAL start is the
    provenance-recorded first_continuous_bar (coverage only), never PnL-derived."""
    prov_path = BINGX_CACHE_DIR / "provenance.json"
    if not prov_path.exists():
        return {}
    try:
        prov = json.loads(prov_path.read_text())
    except Exception:  # noqa: BLE001
        return {}
    start = prov.get("first_continuous_bar")
    if not start:
        return {}
    raw = {
        "2024PARTIAL": {"start": str(start), "end": "2024-12-31T23:00:00Z"},
        "2025": {"start": "2025-01-01T00:00:00Z", "end": "2025-12-31T23:00:00Z"},
        "2026YTD": {"start": "2026-01-01T00:00:00Z", "end": "2026-09-28T23:00:00Z"},
    }
    return raw


def _floors_ok(ck: Dict[str, Any]) -> bool:
    ep = ck.get("episode") or {}
    pl = ck.get("placebo") or {}
    boot = (ep.get("episode_block_bootstrap") or {}).get("resamples")
    perm = ep.get("temporal_edge_permutation") or {}
    perm_draws = perm.get("draws_evaluated")
    perm_distinct = perm.get("distinct_possible_draws")
    perm_mode = perm.get("mode") or ""
    # A complete exact enumeration (draws == distinct possible) is full
    # inference, not an under-counted sample; otherwise the 20k floor applies.
    exact_complete = (perm_mode.startswith("exact_enumeration")
                     and isinstance(perm_distinct, int)
                     and perm_draws is not None
                     and int(perm_draws) == perm_distinct)
    perm_ok = (perm_draws is not None
               and int(perm_draws) >= DRAW_FLOORS["permutation_draws"]) or exact_complete
    runs = (pl.get("placebo") or {}).get("runs")
    return (boot is not None and int(boot) >= DRAW_FLOORS["episode_block_bootstrap_draws"]
            and perm_ok
            and runs is not None and int(runs) >= DRAW_FLOORS["placebo_portfolio_runs"])


def _fold_evaluable(row: Dict[str, Any]) -> bool:
    return (int(row.get("num_trades") or 0) >= 10
            and int(row.get("episodes") or 0) >= 5
            and int(row.get("distinct_crash_days") or 0) >= 5)


def _expected_primary_token(verdict: Dict[str, Any]) -> str:
    """Recompute the B31-corrected primary token from the verdict artifacts."""
    fold_rows = verdict.get("folds") or []
    evaluable = [r for r in fold_rows if _fold_evaluable(r)]
    if len(evaluable) < 2:
        return "C27_UNDERPOWERED"
    pos_eval = sum(1 for r in evaluable if float(r.get("total_pnl") or 0.0) > 0)
    pooled = verdict.get("pooled") or {}
    bh = int(verdict.get("bh_survivors") or 0)
    pos_venues = int(verdict.get("positive_venues") or 0)
    ok = (float(pooled.get("observed_total") or 0.0) > 0
          and float((pooled.get("ci95") or [0, 0])[0]) > 0
          and bh >= 1
          and pos_eval >= 2
          and pos_venues >= 1)
    return "C27_REOPENS_C1_C26" if ok else "C27_NO_GO_ROBUST_TO_VENUE"


def main(argv: List[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="C27 acceptance gate")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args(argv)

    fail: List[str] = []
    pending: List[str] = []

    # ---- prereg --------------------------------------------------------------
    prereg_path = STATE / f"c27_prereg_{TS}.json"
    if not prereg_path.exists():
        print("C27 ACCEPTANCE: FAIL")
        print("missing prereg", prereg_path.name)
        return 1
    prereg = _load(prereg_path)
    if prereg.get("prereg_status") != "PRE_REGISTERED_BEFORE_COMPUTE":
        fail.append("prereg status is not PRE_REGISTERED_BEFORE_COMPUTE")
    if prereg.get("campaign") != "C27":
        fail.append(f"prereg campaign {prereg.get('campaign')} != C27")
    if list(prereg.get("folds") or []) != FOLD_IDS:
        fail.append(f"prereg folds {prereg.get('folds')} != {FOLD_IDS} "
                    f"(2024PARTIAL/2025/2026YTD BingX successor required)")
    if "bingx" not in str(prereg.get("new_venue", "")).lower():
        fail.append("prereg new_venue is not the BingX successor")
    if prereg.get("original_prereg_disposition") != "CLOSEOUT_RETENTION_BLOCKED":
        fail.append("prereg must record the original KuCoin prereg as CLOSEOUT_RETENTION_BLOCKED")
    anchor_rule = prereg.get("anchor_rule") or {}
    if anchor_rule.get("token_ok") != ANCHOR_TOKEN:
        fail.append("prereg anchor_rule.token_ok != PATH_ANCHOR_REPRODUCED (B30 not corrected)")
    dr = prereg.get("decision_rules") or {}
    for key in ("STABLE_POSITIVE_SUBSET", "B30_ANCHOR", "UNDERPOWERED"):
        if key not in dr:
            fail.append(f"prereg decision_rules missing B30/B31-corrected key {key}")
    if "per_venue_pos >= 3" in json.dumps(dr):
        fail.append("prereg still contains the B31 per_venue_pos>=3 defect")
    taker_meta = prereg.get("taker_bps") or {}
    if taker_meta.get("value") is not None:
        fail.append("prereg taker_bps must be null until acquisition records it (never guessed)")
    prereg_sha = _sha(prereg_path)

    arms_cfg = prereg.get("arms", {})
    if not arms_cfg:
        fail.append("no arms registered in C27 prereg")
    arms = list(arms_cfg.keys())
    fidelity_arm = next((a for a, c in arms_cfg.items() if c.get("role") == "FIDELITY_ANCHOR"), None)
    primary_arm = next((a for a, c in arms_cfg.items() if c.get("role") == "PRIMARY"), None)

    # ---- acquisition predecessor / data gates (PENDING, not FAIL, before compute) ----
    c26_passed = (STATE / "c26_decision_verdict_CONSOLIDATED_20261119T121500Z.json").exists()
    if not c26_passed:
        pending.append("C26 ACCEPTANCE: not yet PASS; no C27 cell may run until C26 completes "
                       "(C26 -> C25 -> C24 chain)")

    prov_path = BINGX_CACHE_DIR / "provenance.json"
    folds = _resolve_folds()
    if not folds:
        pending.append("BingX acquisition provenance missing first_continuous_bar; run the "
                       "acquisition gate (fetch_bingx_perp_archive.py + "
                       "derive_verified_universe.py --require-complete-manifest) before compute")
    if not BINGX_UNIVERSE_PATH.exists():
        pending.append("BingX verified universe missing; run derive_verified_universe.py "
                       "--require-complete-manifest for the resolved window")
    prov = None
    if prov_path.exists():
        try:
            prov = _load(prov_path)
        except Exception:  # noqa: BLE001
            prov = None
    if prov is not None and prov.get("taker_bps") is None:
        pending.append("BingX provenance lacks recorded taker_bps; acquisition must record the "
                       "fee schedule (never guess)")
    taker_bps = float(prov["taker_bps"]) if prov and prov.get("taker_bps") is not None else None

    # ---- cells ----------------------------------------------------------------
    missing_cells: List[str] = []
    all_cells_exist = True
    any_cells = False
    for arm in arms:
        for v in VENUES:
            for fid in FOLD_IDS:
                p = STATE / f"c27_ckpt_{arm}_{v}_{fid}_{TS}.json"
                if not p.exists():
                    missing_cells.append(f"{arm}/{v}/{fid}")
                    all_cells_exist = False
                    continue
                any_cells = True
                ck = _load(p)
                if ck.get("prereg_sha256") != prereg_sha:
                    fail.append(f"prereg sha drift in {p.name}")
                if ck.get("unavailable_funding"):
                    continue
                cfg = (ck.get("campaign_artifact") or {}).get("config") or {}
                for k, want in FROZEN_SIGNAL_PATH.items():
                    got = cfg.get(k)
                    if isinstance(want, float):
                        ok = got is not None and abs(float(got) - want) <= 1e-9
                    else:
                        ok = got == want
                    if not ok:
                        fail.append(f"signal-path drift {p.name}: {k}={got} != {want}")
                if taker_bps is not None and arm != fidelity_arm:
                    expected_comm = round(REFERENCE_PX * taker_bps / 10000.0, 6)
                    got_comm = cfg.get("commission_per_share")
                    if got_comm is None or abs(float(got_comm) - expected_comm) > 1e-6:
                        fail.append(f"{p.name}: commission_per_share={got_comm} != recorded "
                                    f"BingX taker bps -> {expected_comm}")

    # ---- B30 determinism anchor (no C26 venue_totals comparison) ---------------
    # The anchor is the FIDELITY_ANCHOR arm (path_base). Gate it on path_base
    # cells only: the old all-cells check reported "path_base incomplete" while
    # path_base was complete and only cost/path_intrabar remained (2026-12-30).
    anchor_arm = fidelity_arm or "path_base"
    anchor_all = True
    anchor_any = False
    for v in VENUES:
        for fid in FOLD_IDS:
            p = STATE / f"c27_ckpt_{anchor_arm}_{v}_{fid}_{TS}.json"
            if not p.exists():
                anchor_all = False
                continue
            anchor_any = True
    det_path = STATE / f"c27_path_base_determinism_{TS}.json"
    det = _load(det_path) if det_path.exists() else None
    fidelity_verdict_path = STATE / f"c27_decision_verdict_{fidelity_arm}_{TS}.json" \
        if fidelity_arm else None
    fidelity_verdict = _load(fidelity_verdict_path) if fidelity_verdict_path and \
        fidelity_verdict_path.exists() else None
    if anchor_all and anchor_any:
        if det is None:
            fail.append("B30 anchor: path_base cells exist but the determinism re-run artifact "
                        "is missing (write it before trusting the fidelity verdict)")
        elif det.get("token") != ANCHOR_TOKEN:
            fail.append(f"B30 anchor: determinism token {det.get('token')!r} != "
                        f"{ANCHOR_TOKEN}")
        else:
            for row in det.get("folds") or []:
                if row.get("status") != "OK" or not row.get("within_1"):
                    fail.append(f"B30 anchor: fold {row.get('fold')} not reproduced within 1.0 "
                                f"(status={row.get('status')}, delta={row.get('delta')})")
        if fidelity_verdict is not None and fidelity_verdict.get("token") != ANCHOR_TOKEN:
            fail.append(f"fidelity arm token {fidelity_verdict.get('token')!r} != {ANCHOR_TOKEN}")
    elif anchor_any:
        pending.append("B30 anchor: path_base cells incomplete; determinism re-run/verdict "
                       "pending until every path_base fold exists at full floors")

    # ---- inference floors ------------------------------------------------------
    if primary_arm and all_cells_exist:
        for v in VENUES:
            for fid in FOLD_IDS:
                cp = STATE / f"c27_ckpt_{primary_arm}_{v}_{fid}_{TS}.json"
                if not cp.exists() or _load(cp).get("unavailable_funding"):
                    continue
                ck = _load(cp)
                if not _floors_ok(ck):
                    fail.append(f"{primary_arm} {v} {fid}: draw floors below 20k/20k/2k/2k")

    # ---- smoke contamination ---------------------------------------------------
    if list(STATE.glob(f"c27_*_{TS}_SMOKE.json")):
        fail.append("SMOKE artifacts present in research_state; remove them and rerun full")

    # ---- arm verdicts + consolidated -------------------------------------------
    for arm in arms:
        p = STATE / f"c27_decision_verdict_{arm}_{TS}.json"
        if not p.exists():
            missing_cells.append(f"verdict:{arm}")
    consolidated_path = STATE / f"c27_decision_verdict_CONSOLIDATED_{TS}.json"
    if not consolidated_path.exists():
        missing_cells.append("verdict:CONSOLIDATED")
    if missing_cells:
        pending.append("missing cells/verdicts (written only after all cells complete): "
                       f"{missing_cells[:8]}")
    else:
        consolidated = _load(consolidated_path)
        verdict = consolidated.get("consolidated_verdict")
        if verdict not in VALID_VERDICTS:
            fail.append(f"invalid consolidated verdict token {verdict!r}")
        if consolidated.get("primary_arm") != primary_arm:
            fail.append("consolidated primary_arm mismatch")
        if consolidated.get("fidelity_arm") != fidelity_arm:
            fail.append("consolidated fidelity_arm mismatch")
        prim = _load(STATE / f"c27_decision_verdict_{primary_arm}_{TS}.json")
        fid = _load(STATE / f"c27_decision_verdict_{fidelity_arm}_{TS}.json")
        if prim.get("token") != verdict:
            fail.append(f"consolidated {verdict!r} != primary arm token {prim.get('token')!r}")
        expected_prim = _expected_primary_token(prim)
        if prim.get("token") != expected_prim:
            fail.append(f"B31 rule mismatch: primary token {prim.get('token')!r} != recomputed "
                        f"{expected_prim!r} (evaluable={prim.get('evaluable_folds')}, "
                        f"positive_evaluable={prim.get('positive_evaluable_folds')}, "
                        f"bh={prim.get('bh_survivors')}, pooled={prim.get('pooled')}, "
                        f"venues={prim.get('positive_venues')})")
        if fid.get("token") != ANCHOR_TOKEN:
            fail.append(f"fidelity arm token {fid.get('token')!r} != {ANCHOR_TOKEN}")
        if det is not None and det.get("token") != ANCHOR_TOKEN:
            fail.append("determinism artifact token != PATH_ANCHOR_REPRODUCED")

    if fail:
        print("C27 ACCEPTANCE: FAIL")
        for x in fail:
            print("  FAIL:", x)
        return 1
    if pending:
        print("C27 ACCEPTANCE: PENDING")
        for x in pending:
            print("  PENDING:", x)
        print("  next: PYTHONPATH=. .venv/bin/python "
              "scripts/run_c27_campaign.py --jobs 4 --resume")
        return 0

    print("C27 ACCEPTANCE: PASS")
    consolidated = _load(consolidated_path)
    print(f"  consolidated={consolidated.get('consolidated_verdict')}")
    print(f"  arm_pooled_totals={consolidated.get('arm_pooled_totals')}")
    print(f"  prereg_sha256={prereg_sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())