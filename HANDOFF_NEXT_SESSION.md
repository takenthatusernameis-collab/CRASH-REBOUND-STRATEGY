# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session

**Timestamp:** 2026-11-30T06:45:06Z
**Repository:** CRASH-REBOUND-STRATEGY
**Session Context:** Sequential adjudication chain C24→C25→C26→C27→C28→C29→C30→C31→C32+

---

## CURRENT STATE SUMMARY

| Campaign | Status | Blocker | Next Action |
|----------|--------|---------|-------------|
| **C24** Margin/Liquidation Fidelity | **PASS** (C24_REOPENS_C1_C23) | — | Complete |
| **C25** Cost/Funding Fidelity | **IN FLIGHT** (39/40 draw chunks; 12 cells remain) | — | **WAIT for completion** |
| **C26** Intrabar Path Fidelity | PENDING | C25 ACCEPTANCE: PASS | Launch after C25 |
| **C27** Next-Venue Replication (KuCoin) | PENDING | C26 ACCEPTANCE: PASS | Launch after C26 |
| **C28** Portfolio Allocation | **FAIL** (fidelity anchor mismatch) | C27 primary-arm missing; anchor ref stale | **RE-RUN after C27 PASS** |
| **C29** Temporal OOS Holdout (archived) | PENDING | C28 ACCEPTANCE: PASS | Launch after C28 |
| **C30** Execution-Realism Stress | PENDING | C29 ACCEPTANCE: PASS | Launch after C29 |
| **C31** Forward-Time Holdout (new window) | PENDING | C30 ACCEPTANCE: PASS + holdout manifests | Launch after C30 |
| **C32** Next-Venue Replication (beyond C27) | PENDING | C31 ACCEPTANCE: PASS | Launch after C31 |

---

## CRITICAL BOTTLENECK: C25 IN FLIGHT

**C25 is the ONLY active work.** Four workers running `run_c25_cost_fidelity_campaign.py --jobs 4 --resume`. Remaining cells:
- `cost_taker_funding/bitget/2025` (pending)
- `cost_taker_funding/bitget/2026YTD` (pending)
- `cost_stress/binance_um/2025` (pending)
- `cost_stress/binance_um/2026YTD` (pending)
- `cost_stress/mexc/2023` (pending)
- `cost_stress/mexc/2024` (pending)
- `cost_stress/mexc/2025` (pending)
- `cost_stress/mexc/2026YTD` (pending)
- `cost_stress/bitget/2023` (pending)
- `cost_stress/bitget/2024` (pending)
- `cost_stress/bitget/2025` (pending)
- `cost_stress/bitget/2026YTD` (pending)

**C25 ACCEPTANCE: PASS unblocks the entire chain.** Do NOT launch C26/C27/C28/C29/C30/C31/C32 until C25 consolidated verdict exists with `C25 ACCEPTANCE: PASS`.

---

## MANDATORY SEQUENTIAL EXECUTION PLAN (NO SHORTCUTS)

### Phase 1: C25 Completion (CURRENT)
```bash
# Monitor C25 until all 12 remaining cells complete and consolidated verdict writes
watch -n 30 'bash scripts/status_c25.sh --direction c25-a 2>&1 | tail -30'
# When status shows C25 ACCEPTANCE: PASS and c25_decision_verdict_CONSOLIDATED_*.json exists:
```

### Phase 2: C26 Intrabar Path Fidelity
```bash
# Launch durable C26 runner (persistent across sessions)
background_process start command="bash scripts/run_c26_durable.sh" persistent=true
# Monitor: bash scripts/status_c26.sh --direction c26-a
# Wait for C26 ACCEPTANCE: PASS (64 cells: 4 arms × 4 venues × 4 folds)
```

### Phase 3: C27 Next-Venue Replication (KuCoin)
```bash
# C27 prereg already exists (kucoin venue, ACQUISITION_VIABLE_KUCOIN_MULTIYEAR)
background_process start command="bash scripts/run_c27_durable.sh" persistent=true
# Monitor: bash scripts/status_c27.sh --direction c27-a
# Wait for C27 ACCEPTANCE: PASS (12 cells: 3 arms × 1 venue × 4 folds)
```

### Phase 4: C28 Portfolio Allocation — **MUST RE-RUN**
```bash
# C28 currently shows FAIL because anchor reference (C27 primary-arm) is missing/stale
# After C27 PASS, the C28 fidelity anchor (alloc_base) will have valid reference
# Re-launch C28 from scratch:
background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true
# Monitor: bash scripts/status_c28.sh --direction c28-a
# Wait for C28 ACCEPTANCE: PASS (32 cells: 2 arms × 4 venues × 4 folds)
```

### Phase 5: C29 Temporal OOS Holdout (Archived Window)
```bash
background_process start command="bash scripts/run_c29_durable.sh --direction c29-a" persistent=true
# Monitor: bash scripts/status_c29.sh --direction c29-a
# Wait for C29 ACCEPTANCE: PASS (32 cells)
```

### Phase 6: C30 Execution-Realism Stress
```bash
background_process start command="bash scripts/run_c30_durable.sh --direction c30-a" persistent=true
# Monitor: bash scripts/status_c30.sh --direction c30-a
# Wait for C30 ACCEPTANCE: PASS (32 cells)
```

### Phase 7: C31 Forward-Time Holdout (New Window 2026-09-29 → 2026-11-21)
```bash
# FIRST: Acquire holdout-window manifests for okx, binance_um, mexc, bitget
# See scripts/acquire_exchange_archive.py and scripts/fetch_*_perp_archive.py
# THEN launch:
background_process start command="bash scripts/run_c31_durable.sh --direction c31-a" persistent=true
# Monitor: bash scripts/status_c31.sh --direction c31-a
# Wait for C31 ACCEPTANCE: PASS (32 cells)
```

### Phase 8: C32 Next-Venue Replication (Beyond C27)
```bash
# C32 prereg already exists (c32-a: next_venue_replication)
# After C31 PASS, anchor reference (C31 primary-arm venue_totals) will exist
background_process start command="bash scripts/run_c32_durable.sh --direction c32-a" persistent=true
# Monitor: bash scripts/status_c32.sh --direction c32-a
# Wait for C32 ACCEPTANCE: PASS (32 cells)
# Run gate: PYTHONPATH=. .venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a
```

---

## GUARDRAILS (NON-NEGOTIABLE)

1. **Sequential adjudication chain is mandatory**: No C(N+1) cell runs until C(N) ACCEPTANCE: PASS.
2. **No reduced draws**: All arms require 20k bootstrap / 20k permutation / 2k placebo / 2k strata.
3. **No synthetic data**: All cells use real exchange USDT-perp data; missing venues = UNAVAILABLE_FUNDING (never zero-filled).
4. **Fidelity anchors are mandatory**: Each campaign's fidelity anchor must reproduce prior primary-arm PnL within ±1.0.
5. **Artifacts are immutable**: Never edit completed campaign outputs.
6. **Durable runners only**: Use `background_process start ... persistent=true` so runs survive session boundaries.
7. **C32 is never optional**: Per HANDOFF no-avoidance rule, once C31 PASS lands, same session MUST open C32 with fresh prereg and durably launch it.

---

## IMMEDIATE NEXT ACTIONS FOR NEXT SESSION

1. **Check C25 status**: `bash scripts/status_c25.sh --direction c25-a`
2. **If C25 still IN FLIGHT**: Monitor until completion. Do not launch anything else.
3. **If C25 ACCEPTANCE: PASS**: Immediately launch C26 durable runner.
4. **Track progress**: Use status scripts for each campaign; they show exact cell completion counts.

---

## KEY FILES TO REFERENCE

- Campaign runners: `scripts/run_c2{5,6,7,8,9,10,11,12}_durable.sh`
- Status probes: `scripts/status_c2{4,5,6,7,8,9,10,11,12}.sh`
- Preregs: `research_state/c{25..32}_prereg_*.json`
- Consolidated verdicts: `research_state/c{24..32}_decision_verdict_CONSOLIDATED_*.json`
- Checkpoints: `research_state/c{25..32}_ckpt_*.json` (existence = cell DONE)

---

**This handoff is the single source of truth for the next session. No session may claim "no authorized work" — the heavy queue C25→C32 is the authorized work.**