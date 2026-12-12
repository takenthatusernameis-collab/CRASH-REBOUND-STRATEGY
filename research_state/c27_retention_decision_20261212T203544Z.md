# C27 Retention Decision — original KuCoin/2023 prereg closed out; conditional
BingX successor pre-registered before compute

**Decision (UTC):** 2026-12-12T20:35:44Z · **Status:**
`DECISION_RECORDED_BEFORE_COMPUTE` · **Compute authorized:** NO ·
**C27 compute to date:** none (zero ckpts/verdicts, verified 20:35Z)

Machine-readable version: `c27_retention_decision_20261212T203544Z.json`
(this file). In any conflict, the JSON governs numbers/statuses.

## Why this exists (removes HANDOFF Bottleneck #29's dead-end)

The futures-correct probe (`c27_futures_retention_probe_20261212T063757Z.json`,
verdict `C27_FUTURES_RETENTION_BLOCKED_NO_2023_PERP`) proves no probed
USDT-perp venue serves the preregistered 2023 fold: KuCoin futures ignores
window params (latest bars only), Gate caps at 10,000 recent bars, Bybit is
403 geo-blocked here, HTX is invalid-symbol/latest-only, and BingX is empty
through 2024-01 but serves 48/48 bars from the 2024-06-15 window onward.
The stage-0 KuCoin viability leg measured **spot** — superseded for
retention. The original prereg (`c27_prereg_20261119T215721Z.*`) is therefore
**closed out as retention-blocked, untouched** — never edited, never spot-
substituted, never silently fold-trimmed.

## Two further structural defects found this session (pre-compute fixes)

- **B30 anchor impossible:** `run_c27_campaign.py:674-681` +
  `verify_c27_focus_campaign.py:117-162` compare the new venue's path_base
  total to C26 `venue_totals` (okx/binance_um/mexc/bitget only). The unseen
  venue defaults to 0.0, so PASS needs a total within 1.0 of zero. The
  prereg says path_base on the new venue "establishes the baseline."
  **Correction:** same-seed/same-cache-SHA determinism re-run reproduces
  each path_base fold within 1.0 → `PATH_ANCHOR_REPRODUCED`.
- **B31 REOPENS unreachable:** `run_c27_campaign.py:687` requires
  `per_venue_pos >= 3` on a single-venue campaign (max 1). Even a perfect
  replication would be labelled `C27_NO_GO_ROBUST_TO_VENUE`.
  **Correction:** `per_venue_pos >= 1`, `>=2` of *evaluable* folds positive,
  pooled CI95 > 0, `>=1` BH survivor. Non-evaluable folds (below the
  >=10 trades / >=5 episodes / >=5 crash-days power floor) are reported
  `UNDERPOWERED` with a power curve and excluded from the denominator.
- **B32 stale references:** runner `:746` names a nonexistent
  `build_c27_prereg.py`; `next_c25_action.sh:201-210` gates on KuCoin paths
  proven unacquirable for 2023. Both are fixed in the same change-set.

## Conditional successor (the only legitimate C27 path)

- **Venue:** BingX swap (only probed never-used USDT-perp venue with
  pre-2025 history). Real perp data only; never Hyperliquid evidence.
- **Frozen spec unchanged:** RSI 21/<20, 9% targets, 48-bar rebound-short
  exit, 40% stop, ETH hedge, $5M volume floor, 120% gross cap, next-open
  entry, seed 20261201, liquidation 14/1/15. Arms and 20k/20k/2k/2k floors
  unchanged.
- **Folds:** `2024PARTIAL` = [first_continuous_bar, 2024-12-31] (first bar
  set at acquisition from coverage/provenance only — probed empty at
  2024-01, serving at 2024-06-15; exact date is an acquisition-gate output,
  never a PnL-derived choice), `2025`, `2026YTD` (to 2026-09-28).

## Authorization — ALL required before any C27 compute

1. C26 ACCEPTANCE: PASS (strict predecessor order).
2. `scripts/fetch_bingx_perp_archive.py` (modeled on
   `fetch_mexc_perp_archive.py`); BingX cache
   (`cache/bingx_1h_<window>/candles/<SYM>.json` + `provenance.json` with
   first_continuous_bar and pagination log; no gap-fill) and verified
   universe via `derive_verified_universe.py --require-complete-manifest`.
   If no continuous history reaching 2024 exists, STOP and record a BingX
   blocker closeout instead.
3. One pre-compute change-set implementing the B30/B31/B32 corrections plus
   BingX loader (same cache contract as `load_kucoin_venue`), taker bps
   from the recorded BingX fee schedule (never guessed), one new TS
   constant across runner/verifier/tests, and updated unit tests proving
   the corrected anchor/decision rules (REOPENS reachable on synthetic
   numbers; heavy battery not run).
4. Tests pass (`tests/test_c27_campaign.py`, `session_gate.py` 21/21
   nice'd) with zero C27 cells computed; the change-set predates compute.
5. Launch `scripts/run_c27_durable.sh`; `verify_c27_focus_campaign.py`
   must print PASS on real full-floor artifacts before C28-A.

Until then `ACQUIRE_C27_KUCOIN_DATA_FIRST` remains the probe gate, read
with this decision as its content. A successor session that re-plans C27
from scratch, launches before C26 PASS, substitutes spot, or trims folds
silently HAS FAILED.
