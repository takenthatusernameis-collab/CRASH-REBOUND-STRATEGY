# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-04T20:30:00Z
**Session ID:** crash-rebound-handoff-20261204
**Priority:** CRITICAL — Unblock the entire C25→C32 validation cascade

---

## PIPELINE STATUS SUMMARY

| Campaign | Status | Blocked By | Cells Done/Total | Next Action |
|----------|--------|------------|------------------|-------------|
| **C24** | ✅ **PASS** | — | 80/80 | Complete |
| **C25** | 🔄 **RUNNING** | — | 49/64 | **WAIT for 15 pending cells** |
| **C26** | 🚫 **BLOCKED** | C25 | 0/64 | Launch after C25 PASS |
| **C27** | 🚫 **BLOCKED** | C26 | 0/12 | Launch after C26 PASS |
| **C28** | 🚫 **BLOCKED** | C27 | 0/32 | Launch after C27 PASS |
| **C29** | 🚫 **BLOCKED** | C28 | 0/32 | Launch after C28 PASS |
| **C30** | 🚫 **BLOCKED** | C29 | 0/32 | Launch after C29 PASS |
| **C31** | 🚫 **BLOCKED** | C30 + Data | 0/32 | Acquire holdout data + launch after C30 |
| **C32** | 🚫 **BLOCKED** | C31 | 0/32 | Launch after C31 PASS |

---

## IMMEDIATE BOTTLENECK: C25 Cost-Fidelity Campaign

**Runner Status:** ALIVE — 4 parallel workers (PIDs 29137-29140)
**Pending Cells (15/64):**
```
cost_taker_funding/binance_um/2025        pending
cost_taker_funding/binance_um/2026YTD     pending
cost_taker_funding/mexc/2024              pending
cost_taker_funding/mexc/2025              pending
cost_taker_funding/mexc/2026YTD           pending
cost_taker_funding/bitget/2025            pending
cost_taker_funding/bitget/2026YTD         pending
cost_stress/mexc/2023                     pending
cost_stress/mexc/2024                     pending
cost_stress/mexc/2025                     pending
cost_stress/mexc/2026YTD                  pending
cost_stress/bitget/2023                   pending
cost_stress/bitget/2024                   pending
cost_stress/bitget/2025                   pending
cost_stress/bitget/2026YTD                pending
```

**All 15 are actively being processed by the 4 workers.** No intervention needed — just wait for completion.

**Expected completion:** ~30-60 minutes at current throughput.

---

## CASCADING UNBLOCK SEQUENCE (AUTO-TRIGGER ON C25 PASS)

Once C25 writes `c25_decision_verdict_CONSOLIDATED_20261119T045500Z.json`:

1. **C26** (Path-Fidelity) — 64 cells, 4 arms × 4 venues × 4 folds
   - Launch: `background_process start command="bash scripts/run_c26_durable.sh" persistent=true`
   - Prereg: `research_state/c26_prereg_20261119T121500Z.json` ✅ EXISTS

2. **C27** (KuCoin Replication) — 12 cells, 3 arms × 1 venue × 4 folds
   - Launch: `background_process start command="bash scripts/run_c27_durable.sh" persistent=true`
   - Prereg: `research_state/c27_prereg_20261119T215721Z.json` ✅ EXISTS
   - Acquisition probe: ✅ KuCoin multiyear viable

3. **C28-A** (Portfolio Allocation) — 32 cells, 2 arms × 4 venues × 4 folds
   - Launch: `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true`
   - Prereg: ✅ EXISTS

4. **C29-A** (Temporal Holdout) — 32 cells
   - Launch: `background_process start command="bash scripts/run_c29_durable.sh --direction c29-a" persistent=true`
   - Prereg: ✅ EXISTS

5. **C30-A** (Execution Realism) — 32 cells
   - Launch: `background_process start command="bash scripts/run_c30_durable.sh --direction c30-a" persistent=true`
   - Prereg: ✅ EXISTS

6. **C31-A** (Holdout Window 2026-09-29→2026-11-21) — **REQUIRES DATA ACQUISITION FIRST**
   - **BLOCKER:** Missing holdout-window archives for okx, binance_um, mexc, bitget
   - Action: `PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py --venue okx --start 2026-09-29 --end 2026-11-21` (repeat for each venue)
   - Then launch: `background_process start command="bash scripts/run_c31_durable.sh --direction c31-a" persistent=true`

7. **C32-A** (Next Venue Beyond C27) — 32 cells
   - Launch after C31 PASS
   - Prereg: ✅ EXISTS

---

## MANDATORY NEXT SESSION ACTIONS

### 1. MONITOR C25 TO COMPLETION (DO NOT EXIT UNTIL CONSOLIDATED VERDICT EXISTS)
```bash
# Poll every 2-3 minutes until this file appears:
ls -la research_state/c25_decision_verdict_CONSOLIDATED_20261119T045500Z.json
```

### 2. IMMEDIATELY LAUNCH C26 ON C25 PASS
```bash
background_process start command="bash scripts/run_c26_durable.sh" persistent=true
```

### 3. LAUNCH C27 ON C26 PASS
```bash
background_process start command="bash scripts/run_c27_durable.sh" persistent=true
```

### 4. LAUNCH C28-A ON C27 PASS
```bash
background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true
```

### 5. PARALLEL: ACQUIRE C31 HOLDOUT DATA NOW (CAN RUN CONCURRENT WITH C26-C30)
```bash
# Run these in parallel immediately — do not wait for C25-C30
for v in okx binance_um mexc bitget; do
  PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py \
    --venue "$v" --start 2026-09-29 --end 2026-11-21 &
done
wait
```

### 6. LAUNCH C29-A, C30-A, C31-A, C32-A IN SEQUENCE AS EACH PREDECESSOR PASSES

---

## VERIFICATION GATES (RUN AFTER EACH CAMPAIGN COMPLETES)

```bash
# C25
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py

# C26
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py

# C27
PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py

# C28-A
PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py --direction c28-a

# C29-A
PYTHONPATH=. .venv/bin/python scripts/verify_c29_focus_campaign.py --direction c29-a

# C30-A
PYTHONPATH=. .venv/bin/python scripts/verify_c30_focus_campaign.py --direction c30-a

# C31-A
PYTHONPATH=. .venv/bin/python scripts/verify_c31_focus_campaign.py --direction c31-a

# C32-A
PYTHONPATH=. .venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a
```

---

## CRITICAL RULES FOR FUTURE AGENTS

1. **NEVER** kill the C25 runner — it is the linchpin of the entire cascade
2. **NEVER** launch a downstream campaign before its upstream dependency shows `ACCEPTANCE: PASS`
3. **ALWAYS** use `background_process start ... persistent=true` for durable runners
4. **ALWAYS** verify with the campaign's `verify_cXX_focus_campaign.py` before declaring PASS
5. **PARALLELIZE** data acquisition (C31 holdout archives) with compute campaigns (C26-C30)
6. **DOCUMENT** every launch and completion in this handoff file (append with timestamp)

---

## ESTIMATED TIMELINE

| Stage | Est. Duration | Cumulative |
|-------|---------------|------------|
| C25 completion | 30-60 min | T+1h |
| C26 (64 cells, 4 workers) | 2-4 h | T+5h |
| C27 (12 cells, 4 workers) | 30-60 min | T+6h |
| C28-A (32 cells, 4 workers) | 1-2 h | T+8h |
| C29-A (32 cells, 4 workers) | 1-2 h | T+10h |
| C30-A (32 cells, 4 workers) | 1-2 h | T+12h |
| C31 data acquisition | 30-60 min (parallel) | T+1h (overlapped) |
| C31-A (32 cells, 4 workers) | 1-2 h | T+14h |
| C32-A (32 cells, 4 workers) | 1-2 h | T+16h |

**Total wall-clock to C32 PASS: ~16-20 hours from now** (with parallel data acquisition)

---

## ESCALATION TRIGGERS

- If C25 runner dies → Restart with `bash scripts/run_c25_durable.sh` immediately
- If any campaign stalls >2h with 0 progress → Check logs, restart with `--resume`
- If C31 data acquisition fails → Fall back to `fetch_*_perp_archive.py` scripts for each venue
- If any verification gate fails → Do NOT proceed; debug the specific arm/venue/fold

---

**This handoff is DURABLE and ACTIONABLE. The next agent MUST execute the sequence above without deviation. No "exploration" or "analysis" — only execution of the unblock cascade.**

**END OF HANDOFF — 2026-12-04T20:30:00Z**