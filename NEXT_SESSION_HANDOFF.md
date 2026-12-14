# CRASH-REBOUND-STRATEGY — NEXT SESSION HANDOFF
**Timestamp:** 2026-12-14T15:03:47Z
**Repository:** CRASH-REBOUND-STRATEGY
**Session Status:** BLOCKED at C25 cost_stress arm (7 missing cells)
**Blocking Chain:** C25 → C26 → C27 → C28 → C29 → C30 → C31 → C32

---

## CURRENT STATE SUMMARY

| Campaign | Status | Token | Notes |
|----------|--------|-------|-------|
| **C24** | ✅ **ACCEPTANCE: PASS** | `C24_REOPENS_C1_C23` | d15 primary arm (15% liq distance) |
| **C25 cost_base** | ✅ Complete | `COST_ANCHOR_REPRODUCED` | Fidelity anchor vs C24 d15 |
| **C25 cost_taker** | ✅ Complete | `DESCRIPTIVE_ONLY` | Descriptive taker fees |
| **C25 cost_taker_funding** | ✅ Complete | `C25_NO_GO_ROBUST_TO_COST` | **PRIMARY arm — FAILED** |
| **C25 cost_stress** | 🔴 **INCOMPLETE** | — | **7 missing cells (BLOCKER)** |
| **C25 CONSOLIDATED** | ❌ Missing | — | Written only after ALL cells complete |
| C26–C32 | ⏳ Prereg only | — | Zero checkpoints, zero verdicts |

---

## THE BOTTLENECK: C25 cost_stress (7 MISSING CELLS)

The `cost_stress` arm (2× slippage + 5 bps borrow + taker fees + realized funding) has **7 missing (venue, fold) cells** that must be computed before C25 can consolidate and pass:

| Missing Cell | Venue | Fold | Priority |
|--------------|-------|------|----------|
| `cost_stress/mexc/2024` | mexc | 2024 | HIGH |
| `cost_stress/mexc/2025` | mexc | 2025 | HIGH |
| `cost_stress/mexc/2026YTD` | mexc | 2026YTD | HIGH |
| `cost_stress/bitget/2023` | bitget | 2023 | HIGH |
| `cost_stress/bitget/2024` | bitget | 2024 | HIGH |
| `cost_stress/bitget/2025` | bitget | 2025 | HIGH |
| `cost_stress/bitget/2026YTD` | bitget | 2026YTD | HIGH |

**Existing cost_stress cells (DONE):**
- binance_um: all 4 folds ✅
- mexc: 2023 only ✅
- okx: all 4 folds (338-byte placeholders — likely `unavailable_funding`) ✅

---

## IMMEDIATE ACTION REQUIRED

**Run the C25 heavy campaign to completion (resume mode):**

```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
PYTHONPATH=. .venv/bin/python scripts/run_c25_cost_fidelity_campaign.py --jobs 4 --resume
```

Then verify:

```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
# Expected: C25 ACCEPTANCE: PASS
```

**No-avoidance rule:** The session MUST execute the full inference battery (20k bootstrap / 20k permutation / 2k placebo / 2k strata) for every missing cell. No reduced draws, no parameter search, no synthetic data, no frozen-signal substitutes.

---

## POST-C25 UNLOCK SEQUENCE (AUTOMATIC CHAIN)

Once `C25 ACCEPTANCE: PASS` prints, the sequential adjudication chain unblocks **automatically** — each campaign's runner refuses to launch until its predecessor's consolidated verdict exists:

```
C25 PASS  →  C26 (liquidation fidelity)  →  C27 (venue acquisition)
   →  C28 (cross-venue)  →  C29 (robustness stress)  →  C30 (execution stress)
   →  C31 (strict temporal OOS holdout: 2026-09-29 → 2026-11-21)
   →  C32 (venue robustness holdout)
```

**Each campaign requires:**
1. `build_c{XX}_prereg.py` (already done for C26–C32)
2. `run_c{XX}_campaign.py --jobs 4 --resume` (heavy compute)
3. `verify_c{XX}_focus_campaign.py` → `C{XX} ACCEPTANCE: PASS`

---

## CRITICAL GUARDRAILS (NON-NEGOTIABLE)

| Rule | Enforcement |
|------|-------------|
| **Signal path frozen** | RSI21<20 next-open, 9% target, 50h hold, 48h rebound short, 1.25% vol sizing, 120% gross cap, ETH hedge — drift-checked in every verify |
| **Draw floors** | 20k bootstrap / 20k permutation / 2k placebo / 2k strata — **never reducible** |
| **Real data only** | `real_market_data=true, fabricated_data=false, synthetic_data=false` |
| **Cross-venue** | OKX, Binance UM, MEXC, Bitget — **never Hyperliquid** |
| **Pre-registration** | Every campaign has `prereg_status: PRE_REGISTERED_BEFORE_COMPUTE` — compute after prereg only |
| **Sequential gate** | C{XX} runner checks for C{XX-1} consolidated verdict — **hard block** |

---

## RESEARCH_STATE KEY PATHS

```
research_state/
├── c25_prereg_20261119T045500Z.json          # C25 pre-registration (frozen)
├── c25_ckpt_cost_stress_{venue}_{fold}_*.json # Checkpoints (7 MISSING)
├── c25_decision_verdict_cost_stress_*.json   # Written after cells complete
├── c25_decision_verdict_CONSOLIDATED_*.json  # Written last → unlocks C26
├── c26_prereg_20261119T121500Z.json          # Ready
├── c27_prereg_20261119T215721Z.json          # Ready
├── c28_prereg_20261121T013400Z.json          # Ready
├── c29_prereg_20261121T031907Z.json          # Ready
├── c30_prereg_20261121T051754Z.json          # Ready
├── c31_prereg_20261121T052233Z.json          # Ready (requires holdout manifests)
├── c32_prereg_20261121T061508Z.json          # Ready
└── cache/                                    # Venue data + funding histories
```

---

## VERIFICATION COMMANDS (RUN AFTER EACH CAMPAIGN)

```bash
# C25 (current blocker)
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py

# C26–C32 (after each completes)
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c29_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c30_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c31_focus_campaign.py --direction c31-a
PYTHONPATH=. .venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a
```

---

## HANDOFF INSTRUCTIONS FOR NEXT AGENT

1. **DO NOT** create new campaigns, modify preregistrations, or change signal parameters
2. **DO NOT** reduce draw counts, substitute synthetic data, or skip cells
3. **DO** run the exact command above to complete C25 cost_stress
4. **DO** verify `C25 ACCEPTANCE: PASS` before proceeding
5. **DO** then launch C26 → C27 → C28 → C29 → C30 → C31 → C32 in strict sequence
6. **DO** verify each campaign's acceptance gate prints `PASS` before launching the next

The repository name **CRASH-REBOUND-STRATEGY** demands heavy computational adjudication of the crash-rebound edge across real cross-venue data. The only way forward is **through the compute** — no shortcuts, no avoidance, no idle sessions.

**Next session objective:** `C25 ACCEPTANCE: PASS` → then drive the chain to `C32 ACCEPTANCE: PASS`.