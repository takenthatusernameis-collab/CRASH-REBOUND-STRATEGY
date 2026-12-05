# HANDOFF: Next Agentic Work Session
**Timestamp:** 2026-12-05T22:59:16Z
**Repository:** CRASH-REBOUND-STRATEGY

---

## PROJECT STATE SUMMARY

This is a **quantitative crash-rebound strategy validation pipeline** with a strict sequential adjudication chain:
**C24 → C25 → C26 → C27 → C28 → C29 → C30 → C31 → C32+**

### Current Campaign Status (verified via acceptance gates):

| Campaign | Status | Blocker |
|----------|--------|---------|
| **C25** (Cost/Funding Fidelity) | **IN FLIGHT — PENDING** | 16 missing cells (cost_taker_funding arm across venues/folds) |
| C26 (Path Fidelity) | BLOCKED | C25 ACCEPTANCE not PASS |
| C27 (Next-Venue Replication) | BLOCKED | C26 ACCEPTANCE not PASS |
| C28 (Portfolio Allocation) | **FAIL** | Anchor mismatch (C27 not run → anchor ref missing) |
| C29 (Temporal Holdout) | BLOCKED | C28 ACCEPTANCE not PASS |
| C30 (Execution Realism Stress) | BLOCKED | C29 ACCEPTANCE not PASS |
| C31 (Strict Temporal OOS Holdout) | BLOCKED | C30 ACCEPTANCE not PASS + holdout manifests missing |
| C32 (Next Focus Campaign) | BLOCKED | C31 ACCEPTANCE not PASS |

**Critical Path:** C25 is the **only campaign that can run right now**. All downstream campaigns are hard-blocked by the sequential gate logic (no cell may run until predecessor PASS).

---

## IMMEDIATE TASK FOR NEXT SESSION

### **COMPLETE C25 CAMPAIGN TO PASS**

**Command to run:**
```bash
PYTHONPATH=. .venv/bin/python scripts/run_c25_cost_fidelity_campaign.py --jobs 4 --resume
```

**Or durably (survives session boundaries):**
```bash
background_process start command="bash scripts/run_c25_durable.sh" persistent=true
```

**What C25 needs:**
- 4 arms × 4 venues × 4 folds = 64 cells total
- Currently 16 cells missing (all `cost_taker_funding` arm for binance_um/mexc across 2024/2025/2026YTD folds)
- Draw floors: 20k bootstrap / 20k permutation / 2k placebo / 2k strata per cell
- Cost anchor: `cost_base` arm must reproduce C24 d15 primary venue_totals within ±1.0
- No signal-path/cost drift allowed (frozen to C24 sentinel)

**Expected duration:** ~3-4 hours on 4 jobs (resumable via `--resume` and draw checkpoints every 500 subsets)

---

## NO-AVOIDANCE RULE (ENFORCED BY GATES)

> **PENDING is NOT done.** Per the handoff no-avoidance rule, a PENDING gate means the session **must execute the heavy battery until the gate prints PASS**. No session may claim "no authorized work" while C25 is PENDING.

The verify scripts are the **single source of truth**. Run them to confirm state:
```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
```

---

## WHY THIS MATTERS

The repository name **CRASH-REBOUND-STRATEGY** reflects the core research question: *Does the crash-rebound edge survive successive fidelity axes (margin → cost/funding → path → allocation → holdout → execution → forward-time)?*

- **C24 PASS** (margin/liquidation fidelity) → **C25 IN FLIGHT** (cost/funding fidelity)
- Every subsequent campaign adds one fidelity axis
- **C32+** is the open-ended "next focus campaign" queue — but **cannot start until C31 PASS**
- **C31 cannot start until C30 PASS** → **C30 until C29** → **C29 until C28** → **C28 until C27** → **C27 until C26** → **C26 until C25**

**Unblocking C25 unblocks the entire chain.**

---

## VERIFICATION CHECKLIST FOR NEXT SESSION

- [ ] Run `verify_c25_focus_campaign.py` → confirm PENDING with missing cells
- [ ] Launch `run_c25_cost_fidelity_campaign.py --jobs 4 --resume` (or durable wrapper)
- [ ] Monitor progress via `research_state/c25_run_*.log` and checkpoint counts
- [ ] Re-run `verify_c25_focus_campaign.py` periodically until **C25 ACCEPTANCE: PASS**
- [ ] Once C25 PASS: immediately run `verify_c26_focus_campaign.py` → will show C26 ready to launch
- [ ] Continue the chain without pause — each campaign must reach PASS before the next starts

---

## KEY FILES TO KNOW

- `scripts/verify_c25_focus_campaign.py` — C25 acceptance gate (run this to check status)
- `scripts/run_c25_cost_fidelity_campaign.py` — C25 campaign runner
- `scripts/run_c25_durable.sh` — Durable wrapper for background execution
- `research_state/c25_prereg_20261119T045500Z.json` — C25 pre-registration (frozen config)
- `research_state/c25_ckpt_*_20261119T045500Z.json` — Cell checkpoints (resumable)
- `research_state/c25_decision_verdict_*_20261119T045500Z.json` — Arm verdicts (written after all cells done)
- `research_state/c25_decision_verdict_CONSOLIDATED_20261119T045500Z.json` — Final consolidated verdict (gate looks for this)

---

## BOTTLENECK REMOVAL

**The only bottleneck is C25 completion.** No other work is possible until C25 PASS. Do not:
- Attempt to run C26-C32 (gates will refuse)
- Build new preregs for downstream campaigns (already exist, just blocked)
- Investigate C28 FAIL (it's a symptom of C27 not running, which waits on C26, which waits on C25)

**Focus 100% on driving C25 to PASS.** The heavy compute is the work; the gates ensure no avoidance.

---

**Next session must pick up exactly here: run C25 to completion, verify PASS, then immediately unblock C26.**