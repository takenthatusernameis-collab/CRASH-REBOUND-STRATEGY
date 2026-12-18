# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session

**Timestamp:** 2026-12-18T09:32:58Z
**Repository:** CRASH-REBOUND-STRATEGY
**Pipeline Stage:** C26 Path & Per-Trade Funding Fidelity (BLOCKED — bottleneck)

---

## Current Pipeline Status (C25→C32 Chain)

| Campaign | Status | Blocking Reason |
|----------|--------|-----------------|
| **C25** Cost Stress | **PASS** ✓ | `C25_NO_GO_ROBUST_TO_COST` |
| **C26** Path/Funding Fidelity | **PENDING** ← **BOTTLENECK** | 55 missing (arm, venue, fold) cells |
| **C27** BingX Extension | **PENDING** | Blocked on C26 PASS |
| **C28** Allocation Sensitivity | **PENDING** | Blocked on C27 PASS |
| **C29** Holdout Validation | **PENDING** | Blocked on C28 PASS |
| **C30** Execution Fidelity | **PENDING** | Blocked on C29 PASS |
| **C31** Holdout Primary | **PENDING** | Blocked on C30 PASS + archive manifests missing |
| **C32** Venue Base | **PENDING** | Blocked on C31 PASS |

**Chain:** C25 ✓ → C26 ✗ → C27 ✗ → C28 ✗ → C29 ✗ → C30 ✗ → C31 ✗ → C32 ✗

---

## C26 — The Bottleneck (MUST CLEAR FIRST)

**Verification output:**
```
C26 ACCEPTANCE: PENDING
  PENDING: 55 missing (arm, venue, fold) cells; first:
  ['path_base/mexc/2024', 'path_base/mexc/2025', 'path_base/mexc/2026YTD',
   'path_base/bitget/2023', 'path_base/bitget/2024', 'path_base/bitget/2025']
  PENDING: missing verdict artifacts
  next: PYTHONPATH=. .venv/bin/python scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume
```

**C26 Structure:**
- **4 arms:** `path_base` (fidelity anchor), `path_funding_trade`, `path_intrabar_adverse_first`, `path_intrabar_combined` (primary)
- **4 venues:** `okx`, `binance_um`, `mexc`, `bitget`
- **4 folds:** `2023`, `2024`, `2025`, `2026YTD`
- **Total cells:** 4 × 4 × 4 = 64 (9 have checkpoints, 55 missing)
- **Per-cell inference floor:** 20k bootstrap draws + 20k permutation draws + 2k placebo runs
- **Estimated compute:** ~3.2 hours per primary-arm cell × 4 venues × 4 folds = ~51 hours wall-time (4 parallel jobs)

**Launch command (durable, survives session boundaries):**
```bash
background_process start command="bash scripts/run_c26_durable.sh" persistent=true
```

Or direct foreground (for monitoring):
```bash
PYTHONPATH=. .venv/bin/python scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume
```

---

## No-Avoidance Rule (Enforced by Verify Gates)

**PENDING ≠ DONE.** Per the handoff protocol, any `PENDING` gate output means the session **must execute the heavy battery** until the gate prints `PASS`. The verify scripts are the authoritative progress check — they cannot be bypassed, stubbed, or "acknowledged away."

**Next session MUST:**
1. Launch C26 durable runner (persistent background process)
2. Monitor progress via `scripts/status_c26.sh` or log tail
3. Re-run `verify_c26_focus_campaign.py` until it prints `C26 ACCEPTANCE: PASS`
4. Only then proceed to C27 → C28 → C29 → C30 → C31 → C32 in sequence

---

## Repository Context: CRASH-REBOUND-STRATEGY

This is a **quantitative crash-rebound trading strategy validation pipeline** for Hyperliquid hourly perpetuals. The strategy:
- **Trigger:** RSI(21) < 20 (spec-primary) or -2% price drop with volume spike
- **Entry:** Next hourly open (spec-literal) or rebound confirmation candle
- **Sizing:** 1.25% of 24h USD volume (spec-compliant, not a free parameter)
- **Risk:** 8× usual hourly range safety stop, +9% target, 50h time exit
- **Hedge:** ETH hedge on every leg (vol-scaled, capped at 3×)
- **Execution realism:** Hourly bar simulation with fees, funding, slippage proxy, liquidation checks — **NOT** 20s order slicing or L2 order-book impact (explicitly documented limitation)

Each campaign (C20–C32) adds a validation dimension:
- C24: Margin fidelity (liquidation, funding, slippage)
- C25: Cost stress (taker fees, funding, slippage multipliers)
- C26: **Intrabar path ordering + per-trade funding fidelity** ← CURRENT BLOCKER
- C27: BingX venue extension
- C28: Allocation sensitivity
- C29: Holdout window (2026-09-29 → 2026-11-21)
- C30: Execution fidelity (full realism stack)
- C31: Holdout primary (fresh data, no lookback)
- C32: Venue base (cross-venue robustness)

---

## Immediate Action for Next Session

```bash
# 1. Ensure venv exists (bootstrap if needed)
bash scripts/bootstrap_env.sh

# 2. Launch C26 durable runner (persistent=true survives session/turn boundaries)
background_process start command="bash scripts/run_c26_durable.sh" persistent=true

# 3. Monitor
background_process logs <c26_process_id>
# or
tail -f research_state/c26_run_*.log

# 4. Verify progress (repeat until PASS)
python3 scripts/verify_c26_focus_campaign.py
```

**Do not** start C27, C28, C29, C30, C31, or C32 — they are gated and will refuse to run until C26 PASS.

---

## Durable Handoff Commitment

This handoff is written to `HANDOFF.md` in the repository root. The next agentic session **must** read this file first and resume from the C26 bottleneck. No session may claim progress without the verify gate printing `PASS`.

**Next focus campaign:** C26 Path & Per-Trade Funding Fidelity — 55 cells, ~51 hours compute, zero avoidance.