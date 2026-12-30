#!/usr/bin/env python3
"""C27 — NEXT INDEPENDENT USDT-PERP VENUE REPLICATION of the frozen crash-rebound edge.

C27-T1 is the mandatory successor to C26 in the `C24 -> C25 -> C26 -> C27+` heavy queue.
The original C27 KuCoin/2023-2026 prereg (TS 20261119T215721Z) is CLOSED OUT as
C27_FUTURES_RETENTION_BLOCKED_NO_2023_PERP: no probed USDT-perp venue serves the
preregistered 2023 fold (KuCoin futures returns latest bars only; Bybit 403; Gate caps
recent bars; HTX latest-only). This runner implements the conditional BingX successor
recorded in research_state/c27_retention_decision_20261212T203544Z.*: real BingX swap
data only, folds 2024PARTIAL [first_continuous_bar, 2024-12-31] / 2025 / 2026YTD, with
the B30 corrected anchor (no C26 venue_totals comparison for a venue C26 never ran),
the B31 corrected primary rule (>=2 EVALUABLE folds positive, >=1 BH survivor, pooled
CI95 > 0, single venue positive; <2 evaluable folds -> C27_UNDERPOWERED), and the B32
stale-reference fix. This is new data + a frozen spec, not a same-data rerun and not a
parameter search.

C27 may NOT launch until C26 ACCEPTANCE: PASS and the acquisition/pre-compute change-set
conditions in the prereg are met (BingX cache + provenance with first_continuous_bar and
recorded taker bps, verified universe, tests, zero C27 cells). This runner refuses heavy
compute until the C26 consolidated verdict and the BingX provenance exist.

Arms (pre-registered; ONLY intrabar_adverse_first / per_trade_funding / commission vary;
signal path, liquidation distance, cost model frozen at C24/C25 sentinel;
liquidation distance fixed at C24 primary = 15%: maint=14, buffer=1):
  path_base            : FIDELITY_ANCHOR. C25 primary-arm model on the new venue;
                         establishes the BingX baseline via a same-seed/same-cache-SHA
                         determinism re-run (PATH_ANCHOR_REPRODUCED).
  cost_taker_funding   : PRIMARY. venue taker bps + venue-mean funding scalar;
                         the C27 adjudication arm on BingX (B31-corrected
                         C27_REOPENS_C1_C26 / C27_NO_GO_ROBUST_TO_VENUE /
                         C27_UNDERPOWERED).
  path_intrabar_combined: DESCRIPTIVE. per-trade realized funding + intrabar
                         adverse-first sequencing on BingX (DESCRIPTIVE_ONLY).

Run (from repo root, after C26 ACCEPTANCE: PASS and the acquisition/change-set gates):
  PYTHONPATH=. .venv/bin/python scripts/run_c27_campaign.py --jobs 4 --resume
  PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py   # -> C27 ACCEPTANCE: PASS
  bash scripts/status_c27.sh
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import glob
import json
import random
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

import scripts.run_c20_cross_venue_campaign as c20  # noqa: E402
import scripts.run_c23_bitget_campaign as c23  # noqa: E402
from scripts import draw_checkpoint  # noqa: E402
from scripts.run_portfolio import run_portfolio_simulation  # noqa: E402
from src.strategy.config import StrategyConfig  # noqa: E402

TS = "20261217T034500Z"
STATE = REPO / "research_state"
PREREG = STATE / f"c27_prereg_{TS}.json"
SEED = 20261201

FOLD_IDS = ["2024PARTIAL", "2025", "2026YTD"]
FOLDS_RAW: List[Dict[str, str]] = [
    {"id": "2024PARTIAL", "start": "RESOLVED_FROM_PROVENANCE", "end": "2024-12-31T23:00:00Z"},
    {"id": "2025", "start": "2025-01-01T00:00:00Z", "end": "2025-12-31T23:00:00Z"},
    {"id": "2026YTD", "start": "2026-01-01T00:00:00Z", "end": "2026-09-28T23:00:00Z"},
]
# Resolved at runtime from the BingX cache provenance (first_continuous_bar). The
# 2024PARTIAL start is an acquisition-gate output from coverage/provenance only;
# it is never PnL-derived and never guessed.
FOLDS: List[Dict[str, str]] = list(FOLDS_RAW)

# C27 runs on the new venue (bingx) only; the C24-C26 venues are NOT re-scored.
def _resolve_bingx_cache_dir() -> Path:
    """Resolve the acquired BingX cache by its resolved window (2024 retention start)."""
    matches = sorted((REPO / "research_state" / "cache").glob("bingx_1h_*_20260928"))
    for cand in reversed(matches):
        if (cand / "provenance.json").exists():
            return cand
    return REPO / "research_state/cache/bingx_1h_20240101_20260928"


BINGX_CACHE_DIR = _resolve_bingx_cache_dir()
BINGX_UNIVERSE_PATH = REPO / "research_state/universe_bingx_verified.json"
VENUES = ["bingx"]

# Liquidation distance fixed at the C24 primary arm (d15): maint=14, buffer=1 => 15%.
LIQ_MAINT = 14.0
LIQ_BUFFER = 1.0
LIQ_DISABLE = False

PRIMARY_ARM = "cost_taker_funding"
FIDELITY_ARM = "path_base"

ARMS: Dict[str, Dict[str, Any]] = {
    "path_base": {
        "slippage_pct": 0.0005,
        "commission_per_share": 0.001,
        "commission_min": 1.0,
        "funding_rate_pct_per_hour": 0.01,
        "intrabar_adverse_first": False,
        "per_trade_funding": False,
        "role": "FIDELITY_ANCHOR",
    },
    "cost_taker_funding": {
        "slippage_pct": 0.0005,
        "commission_per_share": None,   # resolved per venue (taker bps -> per-share)
        "commission_min": 1.0,
        "funding_rate_pct_per_hour": 0.01,
        "intrabar_adverse_first": False,
        "per_trade_funding": False,
        "role": "PRIMARY",
    },
    "path_intrabar_combined": {
        "slippage_pct": 0.0005,
        "commission_per_share": None,
        "commission_min": 1.0,
        "funding_rate_pct_per_hour": None,   # per-trade realized from cache
        "intrabar_adverse_first": True,
        "per_trade_funding": True,
        "role": "DESCRIPTIVE",
    },
}

REFERENCE_PX = 60000.0

# All arms run the full inference battery (no smoke, no reduced floors).
DRAWS_FULL = {"episode_block_bootstrap": 20000, "permutation": 20000,
              "placebo_portfolio_runs": 2000, "strata_permutation": 2000}

SMOKE = False

_C26_PRIMARY_TS = "20261119T121500Z"


def iso_now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256(path: Path) -> str:
    return c20.sha256_file(path)


def _bingx_provenance() -> Optional[Dict[str, Any]]:
    p = BINGX_CACHE_DIR / "provenance.json"
    if not p.exists():
        return None
    try:
        return json.loads(p.read_text())
    except Exception:  # noqa: BLE001
        return None


def _resolve_folds() -> Optional[List[Dict[str, str]]]:
    """Resolve the pre-registered folds from the BingX acquisition provenance.

    The 2024PARTIAL start is the provenance-recorded first_continuous_bar (coverage
    only). Returns None when the acquisition gate has not recorded it, so the runner
    fails closed instead of guessing a fold boundary.
    """
    prov = _bingx_provenance()
    if not prov:
        return None
    start = prov.get("first_continuous_bar")
    if not start:
        return None
    folds = []
    for raw in FOLDS_RAW:
        fold = dict(raw)
        if fold["id"] == "2024PARTIAL":
            fold["start"] = str(start)
        folds.append(fold)
    return folds


def load_bingx_venue() -> Dict[str, Any]:
    """Load the BingX venue data cache into the same contract as c20.load_venue.

    Raises SystemExit (never fabricates data) if the BingX cache, universe,
    provenance, first_continuous_bar, or recorded taker bps is missing — acquisition
    must precede any C27 compute.
    """
    cache_dir = BINGX_CACHE_DIR
    universe_path = BINGX_UNIVERSE_PATH
    if not cache_dir.is_dir():
        raise SystemExit(
            f"BingX cache dir not found: {cache_dir}. Run the acquisition gate "
            f"(scripts/fetch_bingx_perp_archive.py) first (never fabricate data).")
    if not universe_path.exists():
        raise SystemExit(
            f"BingX universe file not found: {universe_path}. "
            f"Run scripts/derive_verified_universe.py --require-complete-manifest first.")
    prov_path = cache_dir / "provenance.json"
    if not prov_path.exists():
        raise SystemExit(
            f"BingX provenance not found: {prov_path}. The acquisition gate must record "
            f"first_continuous_bar and the recorded taker bps (never guess).")
    provenance = json.loads(prov_path.read_text())
    if not provenance.get("first_continuous_bar"):
        raise SystemExit(
            "BingX provenance lacks first_continuous_bar; the acquisition gate must "
            "resolve the 2024PARTIAL start from coverage/provenance only.")
    taker_bps = provenance.get("taker_bps")
    if taker_bps is None:
        raise SystemExit(
            "BingX provenance lacks recorded taker_bps; the acquisition gate must record "
            "the fee schedule (never guess).")
    universe = json.loads(universe_path.read_text())
    symbols = [str(s).upper() for s in (universe.get("selected_symbols") or universe.get("symbols") or [])]
    candles: Dict[str, List[Dict[str, Any]]] = {}
    missing: List[str] = []
    for sym in symbols:
        p = cache_dir / "candles" / f"{sym}.json"
        if not p.exists():
            missing.append(sym)
            continue
        candles[sym] = c20.load_candles(p)
    return {
        "venue": "bingx",
        "venue_label": "BingX",
        "cache_dir": cache_dir,
        "universe_path": universe_path,
        "universe": universe,
        "symbols": symbols,
        "candles": candles,
        "missing": missing,
        "manifest_sha256": c20.sha256_file(prov_path),
        "universe_sha256": c20.sha256_file(universe_path),
        "taker_bps": float(taker_bps),
        "taker_bps_source": provenance.get("taker_bps_source"),
        "provenance": provenance,
    }


VENUE_LOADERS = {"bingx": load_bingx_venue}


def _taker_commission_per_share(taker_bps: float) -> float:
    return round(REFERENCE_PX * float(taker_bps) / 10000.0, 6)


# ---- per-trade realized funding acquisition (shared with C25/C26) ------------

_FUNDING_LOOKUP_CACHE: Dict[str, Optional[Dict[Tuple[str, int], float]]] = {}


def _funding_csv_path(venue: str) -> Optional[Path]:
    matches = glob.glob(str(STATE / "cache" / f"{venue}_funding_*"))
    if not matches:
        return None
    return Path(matches[0]) / "funding_history.csv"


def _load_funding_lookup(venue: str) -> Optional[Dict[Tuple[str, int], float]]:
    """Load realized per-(symbol, timestamp_ms) funding rates from the venue cache.

    Returns None when no cache exists (venue is UNAVAILABLE_FUNDING for funding
    arms; never zero-filled).
    """
    if venue in _FUNDING_LOOKUP_CACHE:
        return _FUNDING_LOOKUP_CACHE[venue]
    p = _funding_csv_path(venue)
    if p is None or not p.exists():
        _FUNDING_LOOKUP_CACHE[venue] = None
        return None
    lookup: Dict[Tuple[str, int], float] = {}
    try:
        with p.open(newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                sym = row["symbol"].upper()
                ts_ms = int(row["funding_time_ms"])
                rate = float(row["funding_rate"])
                lookup[(sym, ts_ms)] = rate * 100.0 / 8.0  # 8h raw rate -> %/hr
    except Exception:  # noqa: BLE001
        _FUNDING_LOOKUP_CACHE[venue] = None
        return None
    _FUNDING_LOOKUP_CACHE[venue] = lookup
    return lookup


def _enrich_candles_with_funding(candles: Dict[str, List[Dict[str, Any]]],
                                 lookup: Dict[Tuple[str, int], float]) -> Dict[str, List[Dict[str, Any]]]:
    enriched: Dict[str, List[Dict[str, Any]]] = {}
    for sym, clist in candles.items():
        new_list = []
        for c in clist:
            cc = dict(c)
            key = (sym, int(c.get("timestamp_ms", c.get("timestamp", 0))))
            rate = lookup.get(key)
            if rate is not None:
                cc["funding_rate_pct_per_hour"] = rate
            new_list.append(cc)
        enriched[sym] = new_list
    return enriched


def _cfg(arm: str, venue: str,
         funding_lookup: Optional[Dict[Tuple[str, int], float]],
         taker_bps: float) -> StrategyConfig:
    spec = ARMS[arm]
    comm = spec["commission_per_share"]
    if comm is None:
        comm = _taker_commission_per_share(taker_bps)
    funding = spec["funding_rate_pct_per_hour"]
    if funding is None and funding_lookup is not None:
        funding = 0.0  # per-bar override active; config value unused
    if funding is None:
        funding = 0.0  # safe default when no funding lookup available
    return StrategyConfig(
        use_rsi_trigger=True, rsi_period=21, rsi_threshold=20.0,
        enable_rebound_short=True, enable_eth_hedge=True,
        enable_volume_based_sizing=True, min_daily_volume_usd=5_000_000.0,
        target_pct=9.0, rebound_short_target_pct=9.0,
        rebound_short_time_exit_bars=48, entry_spec_literal_next_open=True,
        liquidation_maint_margin_pct=LIQ_MAINT,
        liquidation_buffer_pct=LIQ_BUFFER,
        enable_liquidation_checks=not LIQ_DISABLE,
        slippage_pct=float(spec["slippage_pct"]),
        commission_per_share=float(comm),
        commission_min=float(spec["commission_min"]),
        funding_rate_pct_per_hour=float(funding),
        intrabar_adverse_first=bool(spec["intrabar_adverse_first"]),
        per_trade_funding=bool(spec["per_trade_funding"]),
    )


def _config_payload(cfg: StrategyConfig, arm: str, venue: str,
                    funding_available: bool) -> Dict[str, Any]:
    spec = ARMS[arm]
    return {
        "arm": arm,
        "venue": venue,
        "slippage_pct": cfg.slippage_pct,
        "commission_per_share": cfg.commission_per_share,
        "commission_min": cfg.commission_min,
        "funding_rate_pct_per_hour": cfg.funding_rate_pct_per_hour,
        "funding_available": funding_available,
        "per_trade_funding": cfg.per_trade_funding,
        "intrabar_adverse_first": cfg.intrabar_adverse_first,
        "liquidation_maint_margin_pct": cfg.liquidation_maint_margin_pct,
        "liquidation_buffer_pct": cfg.liquidation_buffer_pct,
        "liquidation_distance_pct": round(cfg.liquidation_maint_margin_pct + cfg.liquidation_buffer_pct, 4),
        "use_rsi_trigger": cfg.use_rsi_trigger,
        "rsi_period": cfg.rsi_period,
        "rsi_threshold": cfg.rsi_threshold,
        "target_pct": cfg.target_pct,
        "rebound_short_target_pct": cfg.rebound_short_target_pct,
        "rebound_short_time_exit_bars": cfg.rebound_short_time_exit_bars,
        "rebound_short_stop_pct": cfg.rebound_short_stop_pct,
        "enable_rebound_short": cfg.enable_rebound_short,
        "enable_eth_hedge": cfg.enable_eth_hedge,
        "enable_volume_based_sizing": cfg.enable_volume_based_sizing,
        "position_size_pct_of_daily_volume": cfg.position_size_pct_of_daily_volume,
        "min_daily_volume_usd": cfg.min_daily_volume_usd,
        "gross_cap_pct": cfg.gross_cap_pct,
        "max_positions": cfg.max_positions,
        "entry_spec_literal_next_open": bool(cfg.entry_spec_literal_next_open),
        "time_exit_max_bars": cfg.time_exit_max_bars,
        "stop_atr_mult": cfg.stop_atr_mult,
        "seed": SEED,
        "prereg_sha256": sha256(PREREG),
    }


def _suffix() -> str:
    return "_SMOKE" if SMOKE else ""


def _stem(arm: str, kind: str) -> str:
    return f"c27_{arm}_{kind}_{TS}{_suffix()}"


def _ckpt(arm: str, venue: str, fid: str) -> str:
    return f"c27_ckpt_{arm}_{venue}_{fid}_{TS}{_suffix()}"


def _exists(stem: str) -> bool:
    return (STATE / f"{stem}.json").exists()


def _load(stem: str) -> Dict[str, Any]:
    return json.loads((STATE / f"{stem}.json").read_text())


def _save(stem: str, payload: Dict[str, Any]) -> None:
    (STATE / f"{stem}.json").write_text(json.dumps(payload, indent=2) + "\n")


def _fold(venue: str, arm: str, fid: str, jobs: int,
          funding_lookup: Optional[Dict[Tuple[str, int], float]]) -> Dict[str, Any]:
    vd = VENUE_LOADERS[venue]()
    spec_fold = next(f for f in FOLDS if f["id"] == fid)
    sv = c23._slice_venue(vd, spec_fold)

    # Per-trade funding arms enrich candles with realized rates; venues without a
    # cache are UNAVAILABLE_FUNDING (never zero-filled).
    spec = ARMS[arm]
    needs_funding = spec["per_trade_funding"]
    funding_available = funding_lookup is not None
    candles = sv["candles"]
    if needs_funding and not funding_available:
        ckpt = {
            "campaign": "C27",
            "arm": arm,
            "mode": "inference",
            "venue": venue,
            "fold": fid,
            "prereg_sha256": sha256(PREREG),
            "unavailable_funding": True,
            "funding_rate_pct_per_hour": None,
            "note": "venue has no realized funding cache; excluded from funding arm",
        }
        _save(_ckpt(arm, venue, fid), ckpt)
        return ckpt

    if needs_funding and funding_available:
        candles = _enrich_candles_with_funding(candles, funding_lookup)

    cfg = _cfg(arm, venue, funding_lookup, vd.get("taker_bps"))

    t0 = time.time()
    eth = sv["candles"].get("ETH")
    res = run_portfolio_simulation(
        candles, config=cfg, capital=100_000.0,
        eth_candles={"ETH": eth} if eth else None,
        require_eth_hedge=bool(cfg.enable_eth_hedge),
    )
    campaign = {
        "schema_version": 1,
        "timestamp": TS,
        "generated_at_utc": iso_now(),
        "run_type": "c27_next_venue_campaign",
        "campaign": "C27",
        "arm": arm,
        "prereg": f"research_state/c27_prereg_{TS}.json",
        "prereg_sha256": sha256(PREREG),
        "real_market_data": True,
        "performance_evidence": True,
        "fabricated_data": False,
        "synthetic_data": False,
        "cross_venue": True,
        "is_hyperliquid_venue_data": False,
        "venue_label": sv["venue_label"],
        "fold": fid,
        "folds": [spec_fold],
        "evidence_warning": (
            "Real exchange USDT-perp data, non-synthetic, CROSS-VENUE vs the Hyperliquid spec; "
            "NOT Hyperliquid performance evidence and must never be relabelled as such."
        ),
        "provenance_caveat": (
            "Real exchange USDT-perp data, non-synthetic, CROSS-VENUE vs the Hyperliquid spec; "
            "NOT Hyperliquid performance evidence and must never be relabelled as such."
        ),
        "data_provenance": {
            "cache_dir": str(sv["cache_dir"].relative_to(REPO)),
            "universe": str(sv["universe_path"].relative_to(REPO)),
            "manifest_sha256": sv["manifest_sha256"],
            "universe_sha256": sv["universe_sha256"],
            "symbols_loaded": sorted(candles.keys()),
            "fold_slice": True,
        },
        "config": _config_payload(cfg, arm, venue, funding_available),
        "results": {
            "num_trades": int(res.get("num_trades", 0)),
            "total_pnl": float(res.get("total_pnl", 0.0)),
            "trades": res.get("trades"),
            "equity_curve": res.get("equity_curve"),
        },
        "wall_seconds": round(time.time() - t0, 1),
    }

    tmp_stem = f"c27_tmp_census_{arm}_{venue}_{fid}" + _suffix()
    prev_ts = c20.TS
    c20.TS = f"{TS}_{arm}_{fid}{_suffix()}"
    prov_path = STATE / f"campaign_results_real_{sv['venue']}_multiyear_specliteral_{c20.TS}.json"
    prov_path.write_text(json.dumps(campaign, indent=2) + "\n")
    try:
        census = c20.build_census(sv, campaign, tmp_stem)
    finally:
        c20.TS = prev_ts
    tmp_path = STATE / f"{tmp_stem}.json"
    if tmp_path.exists():
        tmp_path.unlink()

    episode = _episode(sv, census, cfg, arm, venue, fid, jobs, candles)
    placebo = _placebo(sv, census, cfg, arm, venue, fid, jobs, candles)
    battery = c20.run_battery(
        sv, campaign, episode or {"episode_block_bootstrap": {}},
        _stem(f"{arm}_{venue}_{fid}", "fold_battery"))

    ckpt = {
        "campaign": "C27",
        "arm": arm,
        "mode": "inference",
        "venue": venue,
        "fold": fid,
        "unavailable_funding": False,
        "funding_rate_pct_per_hour": cfg.funding_rate_pct_per_hour,
        "prereg_sha256": sha256(PREREG),
        "campaign_artifact": campaign,
        "census": census,
        "episode": episode,
        "placebo": placebo,
        "battery": battery,
    }
    _save(_ckpt(arm, venue, fid), ckpt)
    for stage in ("perm", "placebo"):
        draw_checkpoint.clear_partials(STATE, "C27", TS, stage=stage,
                                       arm=arm, venue=venue, fold=fid)
    return ckpt


def _meta_header(arm: str, venue: str, fid: str, kind: str) -> Dict[str, Any]:
    return {
        "schema_version": 1,
        "generated_at_utc": iso_now(),
        "campaign": "C27",
        "arm": arm,
        "kind": kind,
        "prereg": f"research_state/c27_prereg_{TS}.json",
        "prereg_sha256": sha256(PREREG),
        "real_market_data": True,
        "fabricated_data": False,
        "synthetic_data": False,
        "cross_venue": True,
        "is_hyperliquid_venue_data": False,
        "venue": venue,
        "fold": fid,
        "provenance_caveat": (
            "Real exchange USDT-perp data, non-synthetic, CROSS-VENUE vs the Hyperliquid spec; "
            "NOT Hyperliquid performance evidence and must never be relabelled as such."
        ),
    }


def _episode(sv: Dict[str, Any], census: Dict[str, Any], cfg: StrategyConfig,
             arm: str, venue: str, fid: str, jobs: int,
             candles: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    memo, rows, meta = c20.build_memo(sv, census, cfg)
    if not meta["memo_matches_signal_gate"]:
        raise SystemExit(
            f"memo mismatch {arm} {venue} {fid}: memo={meta['memo_signals']} "
            f"signal_gate={meta['signal_gate_events']}")
    keys = sorted({(str(r["symbol"]).upper(), int(r["bar_index"]))
                   for r in rows if r.get("signal_gate_pass") and r.get("bar_index") is not None
                   and (str(r["symbol"]).upper(), int(r["bar_index"])) in memo})
    times = {(str(r["symbol"]).upper(), int(r["bar_index"])): str(r["bar_timestamp_utc"])
             for r in rows if r.get("bar_index") is not None and r.get("bar_timestamp_utc")}
    candles_active = {s: candles[s] for s in sorted({k[0] for k in keys} | {"ETH"}) if s in candles}
    canonical = c20.run_memo_portfolio(candles_active, cfg, memo)
    canonical_pnl = float(canonical.get("total_pnl", 0.0))
    episodes = c20.cluster_episodes(keys, times, 98.0)
    ts = c20.trade_summary(canonical)
    draws = DRAWS_FULL
    boot = c20.episode_block_bootstrap(ts["trades"], episodes, draws["episode_block_bootstrap"], SEED)
    perm = _c27_permutation(sv, memo, rows, keys, canonical_pnl, cfg,
                            draws["permutation"], SEED, jobs, arm, venue, fid)
    distinct_days = sorted({times[k][:10] for k in keys if k in times})
    payload = {
        **_meta_header(arm, venue, fid, "fold_episode_edge"),
        "entry_rule": "SPEC_LITERAL_NEXT_OPEN",
        "method": ("Fold episode-block bootstrap + conditional temporal-edge permutation on the "
                   "real portfolio engine; 98h single-linkage episode clustering."),
        "seed": SEED,
        "canonical_replay": ts,
        "episodes": episodes,
        "episode_block_bootstrap": boot,
        "temporal_edge_permutation": perm,
        "effective_independent_sample": {
            "trades": int(canonical.get("num_trades", 0)),
            "symbols": len({k[0] for k in keys}),
            "episodes": len(episodes),
            "distinct_crash_days": len(distinct_days),
        },
        "perm_p": perm.get("p_null_ge_canonical"),
    }
    out = STATE / f"{_stem(f'{arm}_{venue}_{fid}', 'fold_episode_edge')}.json"
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"[episode] {arm} {venue} {fid}: trades={canonical.get('num_trades')} "
          f"pnl={canonical_pnl:.2f} perm_p={perm.get('p_null_ge_canonical')}", flush=True)
    return payload


def _placebo(sv: Dict[str, Any], census: Dict[str, Any], cfg: StrategyConfig,
             arm: str, venue: str, fid: str, jobs: int,
             candles: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    memo, rows, meta = c20.build_memo(sv, census, cfg)
    keys = sorted({(str(r["symbol"]).upper(), int(r["bar_index"]))
                   for r in rows if r.get("signal_gate_pass") and r.get("bar_index") is not None
                   and (str(r["symbol"]).upper(), int(r["bar_index"])) in memo})
    admitted = sorted({(str(r["symbol"]).upper(), int(r["bar_index"]))
                       for r in rows if r.get("trade_opened_canonical") and r.get("bar_index") is not None
                       and (str(r["symbol"]).upper(), int(r["bar_index"])) in memo})
    candles_active = {s: candles[s] for s in sorted({k[0] for k in memo} | {"ETH"}) if s in candles}
    canon_run = c20.run_memo_portfolio(candles_active, cfg, memo)
    canon_pnl = float(canon_run.get("total_pnl", 0.0))
    canon_trades = int(canon_run.get("num_trades", 0))
    choose_k = min(len(admitted) if admitted else canon_trades, len(keys))
    draws = DRAWS_FULL
    n_placebo = draws["placebo_portfolio_runs"]
    rng = random.Random(SEED)
    subsets = [tuple(sorted(rng.sample(keys, choose_k))) for _ in range(n_placebo)]
    results = draw_checkpoint.run_chunked(
        state_dir=STATE, campaign="C27", tag=TS, stage="placebo",
        arm=arm, venue=venue, fold=fid, subsets=subsets, jobs=jobs,
        prereg_sha256=sha256(PREREG), seed=SEED,
        draw_many=draw_checkpoint.make_c20_draw_many(candles_active, memo, cfg, jobs))
    pnls = [r["total_pnl"] for r in results]
    ge = sum(1 for x in pnls if x >= canon_pnl)
    le = sum(1 for x in pnls if x <= canon_pnl)
    pl = {
        "runs": len(results),
        "summary": c20._summ(pnls),
        "p_ge_canonical": ge / len(results) if results else None,
        "canonical_percentile_le": le / len(results) if results else None,
        "prob_total_pnl_positive": sum(1 for x in pnls if x > 0) / len(results) if results else None,
        "ci_low_pnl_2p5": c20._q(pnls, 0.025),
        "ci_high_pnl_97p5": c20._q(pnls, 0.975),
    }
    payload = {
        **_meta_header(arm, venue, fid, "fold_placebo"),
        "entry_rule": "SPEC_LITERAL_NEXT_OPEN",
        "method": ("Deterministic seeded full-portfolio placebo: gate-passing crash-bar subsets of "
                   "fixed size through the real portfolio engine; preserves gates/sizing/cap/occupancy/hedge."),
        "mode": f"deterministic_seeded_draws:{len(results)}_choose_{choose_k}_of_{len(keys)}",
        "seed": SEED,
        "canonical": {"trades": canon_trades, "total_pnl": canon_pnl,
                      "admitted_keys_count": len(admitted)},
        "pool": {"signal_gate_events": len(keys), "choose_k": choose_k},
        "placebo": pl,
        "p_ge_canonical": pl["p_ge_canonical"],
    }
    out = STATE / f"{_stem(f'{arm}_{venue}_{fid}', 'fold_placebo')}.json"
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"[placebo] {arm} {venue} {fid}: pool={len(keys)} choose={choose_k} "
          f"runs={len(results)} p_ge={pl['p_ge_canonical']}", flush=True)
    return payload


def _bh(pvals: Sequence[float], alpha: float = 0.05) -> Tuple[List[bool], List[float], int]:
    return c23._bh(pvals, alpha)


def _c27_permutation(sv: Dict[str, Any], memo: Dict[Any, Any], rows: Sequence[Dict[str, Any]],
                    keys: List[Tuple[str, int]], canonical_pnl: float, cfg: StrategyConfig,
                    draws: int, seed: int, jobs: int,
                    arm: str = "?", venue: str = "?", fid: str = "?") -> Dict[str, Any]:
    """C27 conditional temporal-edge permutation — same estimator as C20/C24/C25/C26,
    draws checkpointed through scripts/draw_checkpoint.py."""

    def _exec(unique, candles_active, memo_w, cfg_w, jobs_w):
        return draw_checkpoint.run_chunked(
            state_dir=STATE, campaign="C27", tag=TS, stage="perm",
            arm=arm, venue=venue, fold=fid, subsets=unique, jobs=jobs_w,
            prereg_sha256=sha256(PREREG), seed=seed,
            draw_many=draw_checkpoint.make_c20_draw_many(candles_active, memo_w, cfg_w, jobs_w))

    return c20.conditional_permutation_null(
        sv, memo, rows, keys, canonical_pnl, cfg, draws, seed, jobs,
        max_permutation_draws=draws, draw_executor=_exec,
        exact_cap=20000, min_unique=20000)


def _venue_blocked_bootstrap(cells: Sequence[float], venues: Sequence[str],
                             draws: int, seed: int) -> Dict[str, Any]:
    """Resample venue blocks with replacement; each draw sums all fold cells of sampled venues."""
    by_venue: Dict[str, List[float]] = {}
    for v, x in zip(venues, cells):
        by_venue.setdefault(v, []).append(float(x))
    blocks = [by_venue[v] for v in by_venue]
    rng = random.Random(seed)
    totals = []
    for _ in range(draws):
        total = 0.0
        for _ in range(len(blocks)):
            total += sum(rng.choice(blocks))
        totals.append(total)
    totals.sort()
    lo = totals[int(0.025 * (len(totals) - 1))]
    hi = totals[int(0.975 * (len(totals) - 1))]
    return {"draws": draws, "ci95": [round(lo, 2), round(hi, 2)],
            "prob_total_gt_0": round(sum(1 for t in totals if t > 0) / len(totals), 4),
            "observed_total": round(sum(cells), 2)}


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
    perm_ok = (perm_draws is not None and int(perm_draws) >= DRAWS_FULL["permutation"]) or exact_complete
    runs = (pl.get("placebo") or {}).get("runs")
    return (boot is not None and int(boot) >= DRAWS_FULL["episode_block_bootstrap"]
            and perm_ok
            and runs is not None and int(runs) >= DRAWS_FULL["placebo_portfolio_runs"])


def _ckpt_resumable(ck: Dict[str, Any]) -> bool:
    """A checkpoint may be reused only if its recorded inference floors are met.

    Under-counted permutation cells (e.g. 19615 recorded for a 20000-draw
    request) are not DONE cells and must be recomputed. A complete exact
    enumeration (draws == distinct possible) is full inference and is
    resumable; otherwise the 20000 permutation floor applies.
    """
    if ck.get("unavailable_funding"):
        return True
    ep = ck.get("episode") or {}
    perm = ep.get("temporal_edge_permutation") or {}
    draws = perm.get("draws_evaluated")
    distinct = perm.get("distinct_possible_draws")
    mode = perm.get("mode") or ""
    exact_complete = (mode.startswith("exact_enumeration")
                     and isinstance(distinct, int)
                     and draws is not None
                     and int(draws) == distinct)
    if draws is not None and int(draws) >= DRAWS_FULL["permutation"]:
        return True
    return exact_complete


def _fold_evaluable(row: Dict[str, Any]) -> bool:
    return (int(row.get("num_trades") or 0) >= 10
            and int(row.get("episodes") or 0) >= 5
            and int(row.get("distinct_crash_days") or 0) >= 5)


def _primary_reopens_ok(pooled: Dict[str, Any], bh_survivors: int,
                       fold_rows: List[Dict[str, Any]],
                       per_venue_pos: int) -> Tuple[bool, str, int, int]:
    """B31-corrected primary rule.

    C27_REOPENS_C1_C26 iff pooled CI95 excludes 0 and is positive AND >=1 BH survivor
    AND >=2 of EVALUABLE folds positive AND the single venue positive (per_venue_pos>=1).
    Fewer than 2 evaluable folds -> C27_UNDERPOWERED (non-evaluable folds excluded from
    the >=2 denominator, never silently trimmed).
    """
    evaluable = [r for r in fold_rows if _fold_evaluable(r)]
    n_eval = len(evaluable)
    pos_eval = sum(1 for r in evaluable if r["total_pnl"] > 0)
    if n_eval < 2:
        return False, "C27_UNDERPOWERED", n_eval, pos_eval
    ok = (pooled["observed_total"] > 0
          and pooled["ci95"][0] > 0
          and bh_survivors >= 1
          and pos_eval >= 2
          and per_venue_pos >= 1)
    return ok, ("C27_REOPENS_C1_C26" if ok else "C27_NO_GO_ROBUST_TO_VENUE"), n_eval, pos_eval


def _path_anchor_token(determinism: Optional[Dict[str, Any]]) -> str:
    if not determinism:
        return "PATH_ANCHOR_UNDETERMINED_C27_DETERMINISM_MISSING"
    if determinism.get("token") == "PATH_ANCHOR_REPRODUCED":
        return "PATH_ANCHOR_REPRODUCED"
    return "PATH_ANCHOR_MISMATCH"


def _path_base_determinism(ckpts: Dict[Tuple[str, str], Dict[str, Any]],
                          draws: Dict[str, Any]) -> Dict[str, Any]:
    """B30 corrected anchor: same-seed/same-cache-SHA canonical re-run of each
    path_base fold total. There is NO C26 venue_totals comparison (C26 never ran
    BingX). Writes c27_path_base_determinism_<TS>.json before the fidelity verdict
    is trusted.
    """
    rows = []
    all_ok = True
    vd = None
    for f in FOLDS:
        ck = ckpts.get(("bingx", f["id"]))
        if not ck or ck.get("unavailable_funding"):
            all_ok = False
            rows.append({"fold": f["id"], "status": "MISSING_OR_UNAVAILABLE"})
            continue
        if not _floors_ok(ck):
            all_ok = False
            rows.append({"fold": f["id"], "status": "DRAW_FLOORS"})
            continue
        try:
            if vd is None:
                vd = load_bingx_venue()
            spec_fold = next(x for x in FOLDS if x["id"] == f["id"])
            sv = c23._slice_venue(vd, spec_fold)
            cfg = _cfg("path_base", "bingx", None, vd.get("taker_bps"))
            eth = sv["candles"].get("ETH")
            res = run_portfolio_simulation(
                sv["candles"], config=cfg, capital=100_000.0,
                eth_candles={"ETH": eth} if eth else None,
                require_eth_hedge=bool(cfg.enable_eth_hedge),
            )
            rerun = float(res.get("total_pnl", 0.0))
            cell = float(ck["campaign_artifact"]["results"]["total_pnl"])
            delta = abs(rerun - cell)
            within = delta <= 1.0
            all_ok = all_ok and within
            rows.append({
                "fold": f["id"], "status": "OK",
                "cell_total_pnl": round(cell, 2),
                "rerun_total_pnl": round(rerun, 2),
                "delta": round(delta, 6), "within_1": within,
            })
        except Exception as exc:  # noqa: BLE001
            all_ok = False
            rows.append({"fold": f["id"], "status": "ERROR",
                         "error": f"{type(exc).__name__}: {exc}"})
    artifact = {
        "schema_version": 1,
        "campaign": "C27",
        "kind": "path_base_determinism",
        "generated_at_utc": iso_now(),
        "prereg": f"research_state/c27_prereg_{TS}.json",
        "prereg_sha256": sha256(PREREG),
        "seed": SEED,
        "cache_sha256": vd.get("manifest_sha256") if vd else None,
        "universe_sha256": vd.get("universe_sha256") if vd else None,
        "folds": rows,
        "token": "PATH_ANCHOR_REPRODUCED" if all_ok else "PATH_ANCHOR_MISMATCH",
        "note": ("B30 corrected anchor: same-seed/same-cache-SHA canonical re-run of each "
                 "path_base fold total; no C26 venue_totals comparison (C26 never ran BingX)."),
    }
    _save(f"c27_path_base_determinism_{TS}", artifact)
    return artifact


def _arm_verdict(arm: str, ckpts: Dict[Tuple[str, str], Dict[str, Any]],
                 draws: Dict[str, Any],
                 determinism: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    venues = sorted({v for v, _ in ckpts})
    cells, cell_venues, rows, fold_rows = [], [], [], []
    unavailable = [f"{v}/{f['id']}" for v in venues for f in FOLDS
                   if ckpts.get((v, f["id"]), {}).get("unavailable_funding")]
    for v in venues:
        for f in FOLDS:
            ck = ckpts.get((v, f["id"]))
            if not ck:
                continue
            if ck.get("unavailable_funding"):
                continue
            camp = ck["campaign_artifact"]["results"]
            battery = ck.get("battery") or {}
            ep = ck.get("episode") or {}
            pl = ck.get("placebo") or {}
            eff = ep.get("effective_independent_sample") or {}
            cells.append(camp["total_pnl"])
            cell_venues.append(v)
            fold_rows.append({
                "venue": v, "fold": f["id"],
                "num_trades": camp["num_trades"],
                "total_pnl": round(camp["total_pnl"], 2),
                "perm_p": (ep.get("temporal_edge_permutation") or {}).get("p_null_ge_canonical"),
                "placebo_p_ge_canonical": pl.get("p_ge_canonical"),
                "episodes": eff.get("episodes"),
                "distinct_crash_days": eff.get("distinct_crash_days"),
                "per_leg": (battery.get("A1_per_leg") or {}),
                "components": (battery.get("A1_components") or {}),
                "exit_reasons": (battery.get("A2_exit_reason") or {}),
            })
            rows.append(camp["total_pnl"])

    bh_survivors = 0
    bh_q = []
    if arm == PRIMARY_ARM and fold_rows:
        pv = [float(r["perm_p"]) if r["perm_p"] is not None else 1.0 for r in fold_rows]
        if pv:
            flags, qvals, n = _bh(pv)
            bh_survivors = n
            bh_q = [round(q, 6) for q in qvals]

    pooled = _venue_blocked_bootstrap(cells, cell_venues, draws["episode_block_bootstrap"], SEED)
    venue_totals = {v: round(sum(r["total_pnl"] for r in fold_rows if r["venue"] == v), 2)
                    for v in venues}
    pos_folds = sum(1 for r in fold_rows if r["total_pnl"] > 0)
    per_venue_pos = sum(1 for v in venues if venue_totals.get(v, 0) > 0)
    evaluable = [r for r in fold_rows if _fold_evaluable(r)]
    n_eval = len(evaluable)
    pos_eval = sum(1 for r in evaluable if r["total_pnl"] > 0)

    if arm == FIDELITY_ARM:
        token = _path_anchor_token(determinism)
    elif arm == PRIMARY_ARM:
        _, token, n_eval, pos_eval = _primary_reopens_ok(
            pooled, bh_survivors, fold_rows, per_venue_pos)
    else:
        token = "DESCRIPTIVE_ONLY"

    return {
        "arm": arm,
        "role": ARMS[arm]["role"],
        "token": token,
        "venues": venues,
        "unavailable_funding": unavailable,
        "folds": fold_rows,
        "venue_totals": venue_totals,
        "pooled": pooled,
        "positive_folds": pos_folds,
        "positive_venues": per_venue_pos,
        "evaluable_folds": n_eval,
        "positive_evaluable_folds": pos_eval,
        "determinism": determinism,
        "bh_family": f"{PRIMARY_ARM}_folds" if arm == PRIMARY_ARM else None,
        "bh_survivors": bh_survivors,
        "bh_qvalues": bh_q,
    }


def _arm_summary(arm: str, ckpts, draws) -> Optional[Dict[str, Any]]:
    required = [(v, f["id"]) for v in VENUES for f in FOLDS]
    missing = [k for k in required if k not in ckpts or ckpts[k].get("unavailable_funding")]
    if arm in (PRIMARY_ARM, FIDELITY_ARM) and missing:
        print(f"[incomplete] {arm}: missing/unavailable {missing[:6]}; no verdict yet",
              flush=True)
        return None
    determinism = _path_base_determinism(ckpts, draws) if arm == FIDELITY_ARM else None
    verdict = _arm_verdict(arm, ckpts, draws, determinism=determinism)
    payload = {
        "schema_version": 1,
        "campaign": "C27",
        "arm": arm,
        "generated_at_utc": iso_now(),
        "prereg": f"research_state/c27_prereg_{TS}.json",
        "prereg_sha256": sha256(PREREG),
        "real_market_data": True,
        "fabricated_data": False,
        "synthetic_data": False,
        "cross_venue": True,
        "is_hyperliquid_venue_data": False,
        "provenance_caveat": (
            "Real exchange USDT-perp data, non-synthetic, CROSS-VENUE vs the Hyperliquid spec; "
            "NOT Hyperliquid performance evidence and must never be relabelled as such."
        ),
        "draws": draws,
        **verdict,
    }
    _save(f"c27_decision_verdict_{arm}_{TS}", payload)
    return payload


def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="C27 next-venue replication campaign runner")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--arms", default=",".join(ARMS))
    ap.add_argument("--venues", default=",".join(VENUE_LOADERS))
    ap.add_argument("--folds", default=",".join(FOLD_IDS))
    ap.add_argument("--smoke", action="store_true",
                    help="tiny draws for wiring validation only; artifacts are NOT acceptable evidence")
    args = ap.parse_args(argv)

    if not PREREG.exists():
        raise SystemExit(f"missing prereg {PREREG}; the new BingX C27 successor prereg must be "
                         f"present (do not run the closed KuCoin prereg TS 20261119T215721Z)")

    prereg = json.loads(PREREG.read_text())
    if prereg.get("prereg_status") != "PRE_REGISTERED_BEFORE_COMPUTE":
        raise SystemExit("C27 prereg is not PRE_REGISTERED_BEFORE_COMPUTE; refusing to run")
    if prereg.get("campaign") != "C27" or "bingx" not in str(prereg.get("new_venue", "")).lower():
        raise SystemExit("C27 runner requires the new BingX successor prereg; the old "
                         "KuCoin/2023 prereg is closed out and must not be computed")
    if list(prereg.get("folds") or []) != FOLD_IDS:
        raise SystemExit(f"C27 prereg folds {prereg.get('folds')} != required {FOLD_IDS}; "
                         f"the 2024PARTIAL/2025/2026YTD BingX successor prereg is required")

    resolved_folds = _resolve_folds()
    if resolved_folds is None:
        raise SystemExit(
            "BingX acquisition provenance is missing first_continuous_bar; run the acquisition "
            "gate (scripts/fetch_bingx_perp_archive.py + derive_verified_universe.py) before any "
            "C27 compute. Never guess the 2024PARTIAL fold start.")
    global FOLDS
    FOLDS = resolved_folds
    print("[c27] resolved folds: "
          + ", ".join(f"{f['id']}[{f['start']}..{f['end']}]" for f in FOLDS), flush=True)

    # C27 is blocked on C26 ACCEPTANCE: PASS, not mere artifact existence: the
    # timestamped CONSOLIDATED can be stale from a prior partial run. Re-run the
    # authoritative C26 gate; PENDING/FAIL must not admit any C27 compute.
    import subprocess

    c26_verifier = REPO / "scripts" / "verify_c26_focus_campaign.py"
    c26_proc = subprocess.run(
        [sys.executable, str(c26_verifier)],
        cwd=str(REPO), capture_output=True, text=True,
    )
    c26_out = (c26_proc.stdout or "") + (c26_proc.stderr or "")
    if c26_proc.returncode != 0 or "C26 ACCEPTANCE: PASS" not in c26_out:
        print("[c27] WARNING: C26 ACCEPTANCE: not yet PASS; no C27 cell may run until C26 completes.",
              flush=True)
        for line in c26_out.splitlines():
            if line.startswith("C26 ACCEPTANCE:") or line.startswith("  FAIL:") or line.startswith("  PENDING:"):
                print(line, flush=True)
        return 0

    arms = [a for a in args.arms.split(",") if a]
    venues = [v for v in args.venues.split(",") if v]
    fold_ids = [f for f in args.folds.split(",") if f]
    unknown_folds = [f for f in fold_ids if f not in {x["id"] for x in FOLDS}]
    if unknown_folds:
        raise SystemExit(f"unknown C27 fold(s) {unknown_folds}; valid: {FOLD_IDS}")
    global SMOKE
    SMOKE = bool(args.smoke)
    draws = DRAWS_FULL

    funding_lookups: Dict[str, Optional[Dict[Tuple[str, int], float]]] = {}
    for v in venues:
        funding_lookups[v] = _load_funding_lookup(v)

    for arm in arms:
        ckpts: Dict[Tuple[str, str], Dict[str, Any]] = {}
        for venue in venues:
            for fid in fold_ids:
                key = (venue, fid)
                if args.resume and _exists(_ckpt(arm, venue, fid)):
                    existing = _load(_ckpt(arm, venue, fid))
                    if _ckpt_resumable(existing):
                        ckpts[key] = existing
                        print(f"[resume] {arm} {venue} {fid}", flush=True)
                        continue
                    print(f"[redo] {arm} {venue} {fid} checkpoint below full floors",
                          flush=True)
                print(f"[run] {arm} {venue} {fid}", flush=True)
                ckpts[key] = _fold(venue, arm, fid, args.jobs,
                                   funding_lookups.get(venue))
                if not ckpts[key].get("unavailable_funding"):
                    print(f"[done] {arm} {venue} {fid} pnl="
                          f"{round(ckpts[key]['campaign_artifact']['results']['total_pnl'], 2)}", flush=True)
                else:
                    print(f"[done] {arm} {venue} {fid} UNAVAILABLE_FUNDING", flush=True)
        if len(venues) == len(VENUE_LOADERS) and len(fold_ids) == len(FOLDS):
            _arm_summary(arm, ckpts, draws)

    all_arms = {}
    for arm in arms:
        p = STATE / f"c27_decision_verdict_{arm}_{TS}.json"
        if p.exists():
            all_arms[arm] = json.loads(p.read_text())
    if PRIMARY_ARM in all_arms and FIDELITY_ARM in all_arms:
        final = {
            "schema_version": 1,
            "campaign": "C27",
            "generated_at_utc": iso_now(),
            "prereg": f"research_state/c27_prereg_{TS}.json",
            "prereg_sha256": sha256(PREREG),
            "real_market_data": True,
            "fabricated_data": False,
            "synthetic_data": False,
            "cross_venue": True,
            "is_hyperliquid_venue_data": False,
            "provenance_caveat": (
                "Real exchange USDT-perp data, non-synthetic, CROSS-VENUE vs the Hyperliquid spec; "
                "NOT Hyperliquid performance evidence and must never be relabelled as such."
            ),
            "primary_arm": PRIMARY_ARM,
            "fidelity_arm": FIDELITY_ARM,
            "arm_tokens": {a: all_arms[a]["token"] for a in all_arms},
            "arm_pooled_totals": {a: all_arms[a]["pooled"]["observed_total"] for a in all_arms},
            "consolidated_verdict": all_arms[PRIMARY_ARM]["token"],
        }
        _save(f"c27_decision_verdict_CONSOLIDATED_{TS}", final)
        print("consolidated:", final["consolidated_verdict"], flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
