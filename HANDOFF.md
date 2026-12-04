# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-04T20:31:36Z
**Session ID:** crash-rebound-handoff-20261204
**Priority:** CRITICAL — Unblock the entire C25→C32 validation cascade
**Source of truth:** This file wins over any historical `HANDOFF_*.md` snapshot.

---

## PIPELINE STATUS SUMMARY

| Campaign | Status | Blocked By | Cells Done/Total | Next Action |
|----------|--------|------------|------------------|-------------|
| **C24** | ✅ **PASS** | — | 80/80 | Complete |
| **C25** | 🔄 **RUNNING** | — | 49/64 | WAIT for 15 pending cells; runner ALIVE |
| **C26** | 🚫 **BLOCKED** | C25 | 0/64 | Launch after C25 PASS |
| **C27** | 🚫 **BLOCKED** | C26 | 0/12 | Launch after C26 PASS |
| **C28** | 🚫 **BLOCKED** | C27 | 0/32 | Launch after C27 PASS |
| **C29** | 🚫 **BLOCKED** | C28 | 0/32 | Launch after C28 PASS |
| **C30** | 🚫 **BLOCKED** | C29 | 0/32 | Launch after C29 PASS |
| **C31** | 🚫 **BLOCKED** | C30 + Data | 0/32 | **Data acquisition launched in parallel (see below)** |
| **C32** | 🚫 **BLOCKED** | C31 | 0/32 | Launch after C31 PASS |

---

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION

**Do not deviate. No exploration, no analysis, no substitutes, no draw-floor reductions, no SMOKE artifacts.**

1. **MONITOR C25 TO COMPLETION (DO NOT EXIT UNTIL CONSOLIDATED VERDICT EXISTS)**
   The C25 runner is ALIVE and auto-resuming via checkpoints. Do not kill it.
   ```bash
   cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
   # Poll every 2-3 minutes until this prints C25 ACCEPTANCE: PASS:
   PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
   # Wait for this file to appear:
   ls -la research_state/c25_decision_verdict_CONSOLIDATED_20261119T045500Z.json
   ```
   If PENDING → wait/monitor. If PASS → go to step 2. If FAIL → diagnose drift/smoke/missing artifacts before relaunch.

2. **IMMEDIATELY LAUNCH C26 ON C25 PASS**
   ```bash
   background_process start command="bash scripts/run_c26_durable.sh" persistent=true
   PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py  # -> C26 ACCEPTANCE: PASS
   ```

3. **LAUNCH C27 ON C26 PASS** → `background_process start command="bash scripts/run_c27_durable.sh" persistent=true` → `verify_c27_focus_campaign.py`

4. **LAUNCH C28-A ON C27 PASS** → `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` → `verify_c28_focus_campaign.py --direction c28-a`

5. **LAUNCH C29-A, C30-A, C31-A, C32-A IN SEQUENCE** as each predecessor passes, each followed by its `verify_cXX_focus_campaign.py --direction cXX-a` gate.

---

## RE-DERIVED LIVE STATE (2026-12-04T20:31:36Z)

**C25 Runner:** ALIVE — parent PID 3063, 4 workers (PIDs 31190-31193), running since ~18:12 UTC, `--jobs 4 --resume`.
**In-flight draw chunks:** 34/40 (cost_stress_mexc_2023).
**Cell completion:**
- cost_base: 16/16 ✅
- cost_taker: 16/16 ✅
- cost_taker_funding: 9/16 (primary arm — OKX excluded, UNAVAILABLE_FUNDING)
- cost_stress: 8/16 (OKX excluded, UNAVAILABLE_FUNDING)

**Pending cells (15/64):**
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

**Missing verdict artifacts:** `c25_decision_verdict_cost_taker_funding_*.json`, `c25_decision_verdict_cost_stress_*.json`, `c25_decision_verdict_CONSOLIDATED_*.json` (written only after all cells complete).

**C25 gate output:** `C25 ACCEPTANCE: PENDING` — 15 missing cells; next: `PYTHONPATH=. .venv/bin/python scripts/run_c25_cost_fidelity_campaign.py --jobs 4 --resume`

---

## BOTTLENOCK REMOVAL — C31 HOLDOUT DATA ACQUISITION (RUNNING IN PARALLEL)

C31-A (holdout window 2026-09-29→2026-11-21) requires archives for okx, binance_um, mexc, bitget before C30 can complete. This is independent of C25–C30 compute, so it is being acquired now to remove the C31 data bottleneck:

- **Persistent background process:** `bgp_242c1f589001eyGVt08Xc6nRqD` (pid 31826)
- **Command:** `for v in okx binance_um mexc bitget; do PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py --venue "$v" --start 2026-09-29 --end 2026-11-21; done`
- **Check:** `background_process status bgp_242c1f589001eyGVt08Xc6nRqD`

Do not wait for C25–C30 to start this; it already runs concurrently.

---

## CASCADING UNBLOCK SEQUENCE (AUTO-TRIGGER ON C25 PASS)

Once C25 writes `c25_decision_verdict_CONSOLIDATED_20261119T045500Z.json`:
1. C26 (Path-Fidelity, 64 cells) — `run_c26_durable.sh` — prereg ✅ EXISTS
2. C27 (KuCoin Replication, 12 cells) — `run_c27_durable.sh` — prereg ✅ EXISTS — KuCoin multiyear viable ✅
3. C28-A (Portfolio Allocation, 32 cells) — `run_c28_durable.sh --direction c28-a` — prereg ✅ EXISTS
4. C29-A (Temporal Holdout, 32 cells) — `run_c29_durable.sh --direction c29-a` — prereg ✅ EXISTS
5. C30-A (Execution Realism, 32 cells) — `run_c30_durable.sh --direction c30-a` — prereg ✅ EXISTS
6. C31-A (Holdout Window 2026-09-29→2026-11-21) — requires C31 data above ✅ (in progress) — `run_c31_durable.sh --direction c31-a`
7. C32-A (Next Venue Beyond C27, 32 cells) — launch after C31 PASS — prereg ✅ EXISTS

---

## VERIFICATION GATES (RUN AFTER EACH CAMPAIGN COMPLETES)

```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py --direction c28-a
PYTHONPATH=. .venv/bin/python scripts/verify_c29_focus_campaign.py --direction c29-a
PYTHONPATH=. .venv/bin/python scripts/verify_c30_focus_campaign.py --direction c30-a
PYTHONPATH=. .venv/bin/python scripts/verify_c31_focus_campaign.py --direction c31-a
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
7. **NO-AVOIDANCE:** `PENDING` is NOT done. Execute the heavy battery (20k bootstrap / 20k permutation / 2k placebo / 2k strata floors) until the gate prints `PASS`. No draw-floor reductions. No SMOKE artifacts in `research_state/`.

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
| C31 data acquisition | 30-60 min (parallel, running now) | overlapped |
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

**This handoff is DURABLE and ACTIONABLE. The next agent MUST execute the sequence above without deviation. Every session MUST end by rewriting `HANDOFF.md` with a fresh timestamp + re-derived state.**

**END OF HANDOFF — 2026-12-04T20:31:36Z**
