# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-05T22:57:03Z
**Repository:** CRASH-REBOUND-STRATEGY
**Session Status:** BLOCKED ON C25 — NO-AVOIDANCE RULE IN EFFECT

---

## EXECUTIVE SUMMARY: THE BOTTLENECK IS C25

The campaign chain **C25 → C26 → C27 → C28 → C29 → C30 → C31 → C32** is **fully blocked** at **C25**.
**C25 ACCEPTANCE: PENDING** — 16 checkpoint cells missing + verdict artifacts absent.
**No C26–C32 cell may run until C25 reaches ACCEPTANCE: PASS.** This is a hard gate, not a suggestion.

---

## CURRENT CAMPAIGN STATE (VERIFIED)

| Campaign | Status | Evidence |
|----------|--------|----------|
| C14–C24 | **PASS** | Consolidated verdicts present in `research_state/` |
| **C25** | **PENDING** | `verify_c25_focus_campaign.py` → 16 missing cells, no verdicts |
| C26 | BLOCKED | Prereg only; gate checks `c25_decision_verdict_CONSOLIDATED` |
| C27 | BLOCKED | Prereg only; gate checks C26 |
| C28 | BLOCKED | Prereg only; gate checks C27 |
| C29 | BLOCKED | Prereg only; gate checks C28 |
| C30 | BLOCKED | Prereg only; gate checks C29 |
| C31 | BLOCKED | Prereg only; gate checks C30 + holdout manifests |
| C32 | BLOCKED | Prereg only; gate checks C31 |

**Verified C25 gate output (2026-12-05T22:57:03Z):**
```
C25 ACCEPTANCE: PENDING
  PENDING: 16 missing (arm, venue, fold) cells; first:
    ['cost_taker_funding/binance_um/2024', 'cost_taker_funding/binance_um/2025',
     'cost_taker_funding/binance_um/2026YTD', 'cost_taker_funding/mexc/2024',
     'cost_taker_funding/mexc/2025', 'cost_taker_funding/mexc/2026YTD']
  PENDING: missing verdict artifacts (written only after all cells complete)
  next: PYTHONPATH=. .venv/bin/python scripts/run_c25_cost_fidelity_campaign.py --jobs 4 --resume
```

---

## MANDATORY NEXT ACTIONS (NO-AVOIDANCE RULE)

**The next agentic session MUST execute the following until `C25 ACCEPTANCE: PASS` prints:**

### 1. COMPLETE C25 HEAVY BATTERY
```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
PYTHONPATH=. .venv/bin/python scripts/run_c25_cost_fidelity_campaign.py --jobs 4 --resume
```
- This runs **4 arms × 4 venues × 4 folds = 64 cells** with full inference:
  - Episode-block bootstrap: **20,000 draws** per cell
  - Conditional temporal-edge permutation: **20,000 draws** per cell
  - Full-portfolio placebo: **2,000 runs** per cell
  - Strata permutation: **2,000 draws** per cell
- **Draw-count floors are NOT reducible.** Any run producing fewer draws is INVALID.
- Signal path is **frozen** (drift-checked against `FROZEN_SIGNAL_PATH` in verify script).
- Liquidation distance fixed at C24 primary: **maint=14%, buffer=1% (15% total)**.
- **Only slippage/commission/funding vary across arms** — everything else is identical.

### 2. VERIFY C25 ACCEPTANCE
```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
```
- **Must print exactly:** `C25 ACCEPTANCE: PASS`
- If it prints `PENDING` → **re-run step 1** (the `--resume` flag picks up missing cells).
- If it prints `FAIL` → **debug the FAIL lines** (prereg drift, signal-path drift, anchor mismatch, draw-floor violation, smoke artifacts, invalid verdict token).

### 3. ONLY AFTER C25 PASS: UNBLOCK C26
```bash
PYTHONPATH=. .venv/bin/python scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py
```
...then C27, C28, C29, C30, C31, C32 in strict sequence.

---

## C25 ARM SPECIFICATION (FOR REFERENCE)

| Arm | Role | Configuration |
|-----|------|---------------|
| `cost_base` | **FIDELITY_ANCHOR** | Current engine model (slippage=5bps, commission=0.001/share, min=$1, funding=0.01%/hr). **Must reproduce C24 d15 primary per-venue/per-fold PnL within ±$1.0** → token `COST_ANCHOR_REPRODUCED`. |
| `cost_taker` | — | Per-venue published taker fee (bps/side) + 5bps slippage + $1 min commission. Both long and short/hedge legs charged. |
| `cost_taker_funding` | **PRIMARY** | `cost_taker` + realized 8h funding on every leg. **This arm drives the consolidated verdict.** |
| `cost_stress` | — | `cost_taker_funding` + 2× slippage + 5bps borrow/financing. |

**Valid consolidated verdicts:** `C25_REOPENS_C1_C24` or `C25_NO_GO_ROBUST_TO_COST`

---

## CRITICAL GUARDRAILS (VIOLATION = INVALID RUN)

1. **NO SYNTHETIC DATA** — All venue data from real cross-venue caches (OKX, Binance UM, MEXC, Bitget).
2. **NO SIGNAL-PATH DRIFT** — Parameters frozen at `FROZEN_SIGNAL_PATH` (RSI-21 ≤ 20, target 9%, rebound short 9%/48bars/40% stop, ETH hedge, volume sizing 1.25%/day, $5M min volume, 120% gross cap, next-open entry, seed=20261201).
3. **DRAW FLOORS ARE ABSOLUTE** — 20k/20k/2k/2k. No exceptions.
4. **NO C25 CELL RUNS BEFORE C24 PASS** — C24 consolidated verdict exists (verified).
5. **NO C26–C32 CELL RUNS BEFORE C25 PASS** — Hard gate in every verify script.

---

## HOW TO CONFIRM PROGRESS IN THIS SESSION

Run the verify script **after every batch** of campaign execution:
```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
```
- **PENDING + missing cells listed** → Continue `--resume` run.
- **PENDING + "missing verdict artifacts"** → All cells done; wait for verdict consolidation (auto-triggered at end of campaign).
- **PASS** → **STOP. C25 complete. Report PASS and move to C26.**

---

## ESCALATION: IF C25 CANNOT PASS

If `verify_c25_focus_campaign.py` returns **FAIL** with:
- **Signal-path drift** → The campaign runner has a bug; do NOT modify frozen params. Fix runner.
- **Anchor mismatch** → `cost_base` failed to reproduce C24 d15 within ±$1.0. Check liquidation params (maint=14, buffer=1) and signal-path fidelity.
- **Draw-floor violation** → Campaign runner produced insufficient draws. Increase compute or fix bootstrap/permutation logic.
- **SMOKE artifacts** → Delete `c25_*_SMOKE.json` files in `research_state/` and rerun full.
- **Invalid verdict token** → Verdict consolidation logic bug. Fix `run_c25_cost_fidelity_campaign.py`.

**Do not proceed to C26 until C25 PASS is verified.** The chain depends on it.

---

## TIMESTAMPED COMMITMENT

**This handoff is binding.** The next agentic session **must not** work on C26–C32, documentation, refactoring, or any other task until `C25 ACCEPTANCE: PASS` is achieved and verified. The no-avoidance rule is enforced by the verify gates themselves — they will print `PENDING: C25 ACCEPTANCE: not yet PASS` and exit 0, forcing the session to execute the C25 heavy battery.

**Target:** `C25 ACCEPTANCE: PASS` → then `C26 ACCEPTANCE: PASS` → ... → `C32 ACCEPTANCE: PASS`.

---

**End of Handoff — 2026-12-05T22:57:03Z**