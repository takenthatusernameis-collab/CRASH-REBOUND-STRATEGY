# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session

**Timestamp:** 2026-11-30T06:54:54Z
**Repository:** CRASH-REBOUND-STRATEGY
**Session Context:** Sequential adjudication chain C24→C25→C26→C27→C28→C29→C30→C31→C32+
**Single durable handoff:** this file mirrors `HANDOFF.md`, which wins on any disagreement. Re-derive live state at session start with `bash scripts/next_c25_action.sh`.

---

## CURRENT STATE SUMMARY

| Campaign | Status | Blocker | Next Action |
|----------|--------|---------|-------------|
| **C24** Margin/Liquidation Fidelity | **PASS** | — | Complete |
| **C25** Cost/Funding Fidelity | **IN FLIGHT** (40/40 draw chunks; 12 real cells remain) | **RUNNER ALIVE** — do not kill, do not relaunch | **WAIT for completion** |
| **C26** Intrabar Path Fidelity | PRE_REGISTERED | C25 ACCEPTANCE: PASS | Launch after C25 |
| **C27** Next-Venue Replication (KuCoin) | PRE_REGISTERED | C26 ACCEPTANCE: PASS | Launch after C26 |
| **C28** Portfolio Allocation | PRE_REGISTERED | C27 ACCEPTANCE: PASS | Launch after C27 PASS |
| **C29** Temporal OOS Holdout (archived) | PRE_REGISTERED | C28 ACCEPTANCE: PASS | Launch after C28 |
| **C30** Execution-Realism Stress | PRE_REGISTERED | C29 ACCEPTANCE: PASS | Launch after C29 |
| **C31** Forward-Time Holdout (new window) | PRE_REGISTERED | C30 ACCEPTANCE: PASS + holdout manifests | Launch after C30 |
| **C32** Next-Venue Replication (beyond C27) | PRE_REGISTERED | C31 ACCEPTANCE: PASS | Launch after C31 |

---

## CRITICAL BOTTLENECK: C25 IN FLIGHT

**C25 is the ONLY active work.** Four workers running `run_c25_cost_fidelity_campaign.py --jobs 4 --resume` (parent PID 2822; worker PIDs churn per cell, now 55021–55024 — never hardcode). Remaining cells:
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

Progress: cost_base 16/16, cost_taker 16/16, cost_taker_funding 14/16, cost_stress 6/16 (44/56 real cells done + 8 UNAVAILABLE_FUNDING skips). Anchor `cost_base` reproduces C24 d15 exactly (okx 28469.71 / binance_um 47613.34 / mexc 38334.15 / bitget 30234.50). `session_gate.py`: 21/21 PASS. ETA ~16–34h. Box saturated (load ~6.6 on 4 cores). In-flight cell `cost_stress_binance_um_2025` at 2.87h — permutation variance, do not kill.

---

## MANDATORY SEQUENTIAL EXECUTION PLAN (NO SHORTCUTS)

### Phase 1: C25 Completion (CURRENT)
```bash
# 1. Re-derive live state first
bash scripts/next_c25_action.sh   # expect ACTION: NONE_RUNNER_ALIVE
# 2. Cheap non-CPU checks
PYTHONPATH=. .venv/bin/python scripts/session_gate.py      # 21/21
bash scripts/check_c25_anchor.sh                           # ANCHOR: OK
# 3. MANDATORY before ending: rewrite HANDOFF.md with fresh timestamp + re-derived counts
#    (satisfies the workflow controller's project_progress gate)
# 4. End cleanly or schedule_wakeup/cron_create a re-check at PACING wake_after (~8h)
#    Do NOT busy-wait / sleep 540 loops; the persistent runner keeps computing across sessions.
```

### Phase 2: C26 Intrabar Path Fidelity (after C25 PASS)
```bash
background_process start command="bash scripts/run_c26_durable.sh" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py   # wait for PASS
```

### Phase 3: C27 Next-Venue Replication (KuCoin) (after C26 PASS)
```bash
background_process start command="bash scripts/run_c27_durable.sh" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py
```

### Phase 4: C28 Portfolio Allocation (after C27 PASS)
```bash
background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py
```

### Phase 5: C29 Temporal OOS Holdout (after C28 PASS)
```bash
background_process start command="bash scripts/run_c29_durable.sh --direction c29-a" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c29_focus_campaign.py
```

### Phase 6: C30 Execution-Realism Stress (after C29 PASS)
```bash
background_process start command="bash scripts/run_c30_durable.sh --direction c30-a" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c30_focus_campaign.py
```

### Phase 7: C31 Forward-Time Holdout (after C30 PASS)
```bash
# FIRST: Acquire holdout-window manifests for okx, binance_um, mexc, bitget
background_process start command="bash scripts/run_c31_durable.sh --direction c31-a" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c31_focus_campaign.py
```

### Phase 8: C32 Next-Venue Replication (Beyond C27) — MANDATORY same-session successor on C31 PASS
```bash
background_process start command="bash scripts/run_c32_durable.sh --direction c32-a" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a
```

If a wrapper reports `already active; not starting a duplicate`, the campaign is already running durably — just run its verifier and wait.

---

## GUARDRAILS (NON-NEGOTIABLE)

1. **Sequential adjudication chain is mandatory**: No C(N+1) cell runs until C(N) ACCEPTANCE: PASS.
2. **No reduced draws**: All arms require 20k bootstrap / 20k permutation / 2k placebo / 2k strata.
3. **No synthetic data**: All cells use real exchange USDT-perp data; missing venues = UNAVAILABLE_FUNDING (never zero-filled).
4. **Fidelity anchors are mandatory**: Each campaign's fidelity anchor must reproduce prior primary-arm PnL within ±1.0.
5. **Artifacts are immutable**: Never edit completed campaign outputs.
6. **Durable runners only**: Use `background_process start ... persistent=true` so runs survive session boundaries.
7. **C32 is never optional**: Per HANDOFF no-avoidance rule, once C31 PASS lands, same session MUST open C32 with fresh prereg and durably launch it.
8. **Worker PIDs churn per cell**: never hardcode; re-derive via `bash scripts/status_c25.sh`.
9. **No busy-wait**: PACING `wake_after=8h`; use `schedule_wakeup`/`cron_create` or end cleanly.

---

## IMMEDIATE NEXT ACTIONS FOR NEXT SESSION

1. **Check C25 status**: `bash scripts/next_c25_action.sh` (expect `ACTION: NONE_RUNNER_ALIVE`)
2. **If C25 still IN FLIGHT**: run cheap checks (`session_gate.py`, `check_c25_anchor.sh`), then rewrite `HANDOFF.md` with fresh timestamp + re-derived counts, then end cleanly or schedule a re-check at ~8h.
3. **If C25 ACCEPTANCE: PASS**: immediately launch C26 durable runner.
4. **Track progress**: use `status_c25.sh` / `verify_c25_focus_campaign.py` / `eta_c25.sh` for exact cell counts.

---

## KEY FILES TO REFERENCE

- Campaign runners: `scripts/run_c2{5,6,7,8,9,10,11,12}_durable.sh`
- Status probes: `scripts/status_c2{4,5,6,7,8,9,10,11,12}.sh`
- Preregs: `research_state/c{25..32}_prereg_*.json`
- Consolidated verdicts: `research_state/c{24..32}_decision_verdict_CONSOLIDATED_*.json`
- Checkpoints: `research_state/c{25..32}_ckpt_*.json` (existence = cell DONE)

---

**This handoff is the single source of truth for the next session. No session may claim "no authorized work" — the heavy queue C25→C32 is the authorized work.**
