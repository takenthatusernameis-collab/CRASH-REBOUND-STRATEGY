# NEXT AGENTIC WORK SESSION — CRASH-REBOUND-STRATEGY HANDOFF

**Timestamp:** 2026-12-10T06:49:48Z
**Repository:** CRASH-REBOUND-STRATEGY
**Current Campaign Chain Position:** C25 → C26 → C27 → C28 → C29 → C30 → C31 → C32

---

## EXECUTIVE SUMMARY

The crash-rebound strategy validation pipeline is **blocked at C25 consolidated verdict**. C24 completed successfully (`C24_REOPENS_C1_C23` on primary arm d15). C25 individual arm verdicts exist but **no consolidated verdict has been produced**, blocking the entire downstream chain (C26-C32).

**Immediate Next Action:** Produce C25 consolidated verdict → Launch C26 campaign.

---

## CAMPAIGN CHAIN STATUS

| Campaign | Status | Verdict | Blockers |
|----------|--------|---------|----------|
| **C24** | ✅ COMPLETE | `C24_REOPENS_C1_C23` (d15 primary) | — |
| **C25** | 🔄 **PARTIAL** | Arms done, **NO CONSOLIDATED** | Must aggregate 4 arm verdicts |
| **C26** | ⏸️ BLOCKED | — | Requires C25 consolidated |
| **C27** | ⏸️ BLOCKED | — | Requires C26 consolidated |
| **C28** | ⏸️ BLOCKED | — | Requires C27 consolidated |
| **C29** | ⏸️ BLOCKED | — | Requires C28 consolidated |
| **C30** | ⏸️ BLOCKED | — | Requires C29 consolidated |
| **C31** | ⏸️ BLOCKED | — | Requires C30 consolidated + holdout manifests |
| **C32** | ⏸️ BLOCKED | — | Requires C31 consolidated |

---

## C25 ARM VERDICTS (EXISTING)

| Arm | Role | Token | Pooled Total | Positive Venues |
|-----|------|-------|--------------|-----------------|
| `cost_base` | FIDELITY_ANCHOR | `COST_ANCHOR_REPRODUCED` | +144,652 | 4/4 |
| `cost_taker` | DESCRIPTIVE | `DESCRIPTIVE_ONLY` | -36,150,302 | 0/4 |
| `cost_taker_funding` | PRIMARY | *(check file)* | *(check file)* | *(check file)* |
| `cost_stress` | DESCRIPTIVE | *(check file)* | *(check file)* | *(check file)* |

**Location:** `research_state/c25_decision_verdict_cost_*_20261119T045500Z.json`

---

## REQUIRED IMMEDIATE WORK

### 1. PRODUCE C25 CONSOLIDATED VERDICT
**Script:** `scripts/verify_c25_focus_campaign.py` (or equivalent consolidation logic)

The C25 campaign uses a **cost-model axis** with 4 arms:
- `cost_base` (FIDELITY_ANCHOR) — baseline execution costs
- `cost_taker` (DESCRIPTIVE) — venue taker commissions
- `cost_taker_funding` (PRIMARY) — taker + per-trade funding
- `cost_stress` (DESCRIPTIVE) — 3x slippage stress

**Consolidation Rules (from prereg):**
- Primary arm = `cost_taker_funding` (role: PRIMARY)
- Fidelity anchor = `cost_base` (role: FIDELITY_ANCHOR)
- Consolidated verdict = primary arm token
- Anchor must reproduce within ±$1/venue vs C24 d15 reference

**Reference Anchor (C24 d15 venue_totals):**
```json
{
  "binance_um": 144651.69,
  "bitget": 30234.49,  // Wait - check C24 file for exact values
  "mexc": 38334.16,    // These are from C25 cost_base, not C24
  "okx": 28469.71
}
```
*Actually check `c24_decision_verdict_CONSOLIDATED_20261119T013154Z.json` for true C24 d15 totals.*

### 2. LAUNCH C26 CAMPAIGN
Once C25 consolidated exists, run:
```bash
PYTHONPATH=. .venv/bin/python scripts/run_c26_campaign.py --direction c26-a --jobs 4 --resume
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py --direction c26-a
bash scripts/status_c26.sh --direction c26-a
```

**C26 Axis:** Path fidelity (intrabar adverse-first + per-trade funding) — `c26-a` direction with `path_base` (FIDELITY_ANCHOR) and `path_fidelity` (PRIMARY) arms.

---

## SEQUENTIAL ADJUDICATION CHAIN — NO AVOIDANCE RULE

**CRITICAL:** Per the HANDOFF protocol, no session may:
- ❌ Idle or declare "no authorized work"
- ❌ Substitute a frozen-signal parameter search
- ❌ Retry closed data acquisitions
- ❌ Zero-fill funding
- ❌ Reduce draw counts (20k bootstrap / 20k permutation / 2k placebo / 2k strata floors)
- ❌ Relaunch a finished campaign
- ❌ Skip any campaign in the chain

**Each campaign MUST complete (ACCEPTANCE: PASS) before the next launches.**

---

## KEY FILES & PATHS

| Purpose | Path |
|---------|------|
| C25 Prereg | `research_state/c25_prereg_20261119T045500Z.json` |
| C25 Arm Verdicts | `research_state/c25_decision_verdict_cost_*_20261119T045500Z.json` |
| C24 Anchor Reference | `research_state/c24_decision_verdict_CONSOLIDATED_20261119T013154Z.json` |
| C26 Runner | `scripts/run_c26_campaign.py` |
| C26 Verifier | `scripts/verify_c26_focus_campaign.py` |
| C26 Prereg | `scripts/build_c26_prereg.py` |
| Portfolio Engine | `scripts/run_portfolio.py` |
| Strategy Core | `src/strategy/crash_rebound.py` |
| Config | `src/strategy/config.py` |
| Risk/Execution | `src/strategy/risk.py` |
| Backtest Engine | `src/backtest/engine.py` |

---

## VERIFICATION CHECKLIST FOR NEXT SESSION

Before claiming progress, verify:
- [ ] C25 consolidated verdict JSON exists at `research_state/c25_decision_verdict_CONSOLIDATED_*.json`
- [ ] C25 consolidated verdict token matches primary arm (`cost_taker_funding`) token
- [ ] C25 anchor (`cost_base`) reproduces C24 d15 within ±$1/venue
- [ ] C26 prereg exists (`scripts/build_c26_prereg.py` run)
- [ ] C26 campaign launches without "C25 ACCEPTANCE: not yet PASS" error
- [ ] All 4 venues × 4 folds = 16 cells execute per arm (or documented unavailable_funding)
- [ ] Draw floors met: 20k bootstrap, 20k permutation, 2k placebo, 2k strata
- [ ] No synthetic data, no zero-filled funding, no reduced draws

---

## CONTEXT FOR FUTURE AGENTS

This is a **heavy compute research pipeline** — each campaign takes hours (20k+ draws × 4 venues × 4 folds × 2 arms). The `--resume` flag enables checkpoint recovery. The `SMOKE` mode (tiny draws) is for wiring validation ONLY — artifacts are NOT acceptable evidence.

**Campaign Axis Progression:**
- C24: Liquidation distance (d15 primary = 15% maint+buffer)
- C25: Execution cost model (taker + funding primary)
- C26: Path fidelity (intrabar adverse-first + per-trade funding)
- C27: Venue acquisition (new venue replication)
- C28: Multi-year cross-venue power
- C29: Hyperliquid native power
- C30: Execution realism stress (3x slippage)
- C31: Strict temporal OOS holdout (2026-09-29 → 2026-11-21)
- C32: Next-venue replication (new independent USDT-perp venue)

**Signal Path (FROZEN since C24):** RSI(21)<20 crash trigger → entry at next hourly open (`entry_spec_literal_next_open=True`) → +9% target → 50h time exit → 48h rebound short at -9% → 1.25% of 24h volume sizing → 120% gross cap equal-share cuts → ETH hedge on every leg → hourly fees/funding/liquidation.

---

## COMMANDS TO RUN NEXT SESSION

```bash
# 1. Check C25 arm verdicts and produce consolidated
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
PYTHONPATH=. python scripts/verify_c25_focus_campaign.py --direction c25-a  # or equivalent

# 2. Verify C25 consolidated exists and token is correct
cat research_state/c25_decision_verdict_CONSOLIDATED_*.json

# 3. Build C26 prereg (if not exists)
PYTHONPATH=. python scripts/build_c26_prereg.py

# 4. Launch C26 campaign (heavy compute - use --resume for checkpoints)
PYTHONPATH=. .venv/bin/python scripts/run_c26_campaign.py --direction c26-a --jobs 4 --resume

# 5. Verify C26
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py --direction c26-a
bash scripts/status_c26.sh --direction c26-a
```

---

**THIS HANDOFF IS DURABLE AND BINDING.** The next agent MUST continue from C25 consolidation → C26 launch. No substitutions, no shortcuts, no avoidance.