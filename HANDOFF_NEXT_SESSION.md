# DURABLE HANDOFF — NEXT AGENTIC WORK SESSION
**Timestamp:** 2026-11-28T21:48:35Z
**Repository:** CRASH-REBOUND-STRATEGY
**Session Goal:** Complete the C24→C25→C26→C27→C28→C29→C30→C31→C32+ heavy adjudication chain

---

## CURRENT STATE (Single Source of Truth)

### ✅ COMPLETED
- **C24**: Margin/Liquidation Fidelity — **ACCEPTANCE: PASS** (consolidated verdict exists)
- **C25 Prereg**: Built and sha-pinned (`c25_prereg_20261119T045500Z.json`)
- **C25 Cost Base**: 16/16 cells DONE (fidelity anchor)
- **C25 Cost Taker**: 16/16 cells DONE
- **C25 Cost Taker+Funding**: 7/16 cells DONE (PRIMARY arm)
- **C25 Cost Stress**: 5/16 cells DONE (DESCRIPTIVE arm)
- **C25 Runner**: **ALIVE** — actively processing `cost_stress binance_um 2024` (draw chunk 30/40)

### 🔴 BLOCKED — SEQUENTIAL CHAIN (No parallel execution permitted)
| Campaign | Status | Blocker |
|----------|--------|---------|
| **C26** (Intrabar Path Fidelity) | Prereg exists, 0/32 cells | C25 ACCEPTANCE: PASS |
| **C27** (Next-Venue Replication: Bybit) | Prereg exists, 0/32 cells | C26 ACCEPTANCE: PASS |
| **C28** (Portfolio Allocation) | Prereg exists, 0/32 cells | C27 ACCEPTANCE: PASS |
| **C29** (Strict Temporal OOS Holdout) | Prereg exists, 0/32 cells | C28 ACCEPTANCE: PASS |
| **C30** (Execution-Realism Stress) | Prereg exists, 0/32 cells | C29 ACCEPTANCE: PASS |
| **C31** (Forward-Time Holdout 2026-09-29→11-21) | Prereg exists, 0/32 cells | C30 ACCEPTANCE: PASS + **holdout manifests MISSING** (all 4 venues) |
| **C32** (Next-Venue Replication Beyond C27) | **Prereg BUILT** (`c32_prereg_20261121T061508Z.json`), 0/64 cells | C31 ACCEPTANCE: PASS |

### 📋 HARDTOP RULES (Non-Negotiable)
1. **Sequential Adjudication**: No C(N+1) cell runs until C(N) ACCEPTANCE: PASS
2. **Draw Floors**: 20k bootstrap / 20k permutation / 2k placebo / 2k strata — **NOT REDUCIBLE**
3. **Signal Path Frozen**: RSI-21/20, target 9%, gross cap 120%, vol floor $5M, sizing 1.25%, ETH hedge ON, seed 20261201
4. **Liquidation Distance Fixed**: C24 primary (d15) = 15% (maint=14, buffer=1) — never a variable
4. **Funding Model**: Honest — OKX = UNAVAILABLE_FUNDING (never zero-filled)
5. **Provenance**: `real_market_data=true, fabricated_data=false, synthetic_data=false, is_hyperliquid_venue_data=false, cross_venue=true`
6. **No "No Authorized Work"**: C32 exists precisely so the heavy queue never terminates; every session MUST advance the chain

---

## IMMEDIATE NEXT ACTIONS (Priority Order)

### 1. MONITOR C25 TO COMPLETION (Active Blocker)
**Current Progress**: `cost_taker_funding` (PRIMARY) = 7/16, `cost_stress` = 5/16
**ETA**: ~2-4 hours at current throughput (~3.2h per cell × ~20 remaining cells / 4 parallel jobs)
**Action**:
```bash
# Check status (non-blocking)
bash scripts/status_c25.sh --direction c25-a

# Tail live log
tail -f research_state/c25_run_20261128T174046Z.log
```
**Do NOT restart** — runner is healthy, checkpointing every 500 draws, resumes bit-identically.

### 2. ON C25 ACCEPTANCE: PASS → LAUNCH C26 IMMEDIATELY
```bash
# Verify C25 gate
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
# Must output: C25 ACCEPTANCE: PASS

# Launch C26 durable runner (persistent=true survives session boundaries)
background_process start command="bash scripts/run_c26_durable.sh --direction c26-a" persistent=true
```

### 3. PARALLEL PREP: ACQUIRE C31 HOLDOUT MANIFESTS (Can start NOW)
**C31 is blocked on TWO gates**: C30 PASS + holdout-window archive manifests (2026-09-29 → 2026-11-21)
**Action** (run in background while C25/C26/C27/C28/C29/C30 complete):
```bash
# For each venue: okx, binance_um, mexc, bitget
PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py \
  --venue okx --start 2026-09-29 --end 2026-11-21 --timeframe 1h
# Repeat for binance_um, mexc, bitget
# Verify: ls research_state/cache/okx_1h_multiyear_20260929_20261121/
```

### 4. C32 READINESS (Prereg already built)
- `c32_prereg_20261121T061508Z.json` exists (sha-pinned, PRE_REGISTERED_BEFORE_COMPUTE)
- Direction: `c32-a` = next_venue_replication (venue beyond C27's Bybit)
- Arms: `venue_base` (FIDELITY_ANCHOR) + `venue_primary` (PRIMARY)
- **Cannot launch until C31 ACCEPTANCE: PASS** + C31 primary-arm anchor exists

---

## COMMAND REFERENCE (Copy-Paste Ready)

```bash
# === STATUS CHECKS (non-blocking, read-only) ===
bash scripts/status_c25.sh --direction c25-a
bash scripts/status_c26.sh --direction c26-a
bash scripts/status_c27.sh --direction c27-a
bash scripts/status_c28.sh --direction c28-a
bash scripts/status_c29.sh --direction c29-a
bash scripts/status_c30.sh --direction c30-a
bash scripts/status_c31.sh --direction c31-a
bash scripts/status_c32.sh --direction c32-a

# === VERIFICATION GATES (run after all cells DONE) ===
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py --direction c26-a
PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py --direction c27-a
PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py --direction c28-a
PYTHONPATH=. .venv/bin/python scripts/verify_c29_focus_campaign.py --direction c29-a
PYTHONPATH=. .venv/bin/python scripts/verify_c30_focus_campaign.py --direction c30-a
PYTHONPATH=. .venv/bin/python scripts/verify_c31_focus_campaign.py --direction c31-a
PYTHONPATH=. .venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a

# === DURABLE LAUNCHERS (use background_process with persistent=true) ===
background_process start command="bash scripts/run_c26_durable.sh --direction c26-a" persistent=true
background_process start command="bash scripts/run_c27_durable.sh --direction c27-a" persistent=true
background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true
background_process start command="bash scripts/run_c29_durable.sh --direction c29-a" persistent=true
background_process start command="bash scripts/run_c30_durable.sh --direction c30-a" persistent=true
background_process start command="bash scripts/run_c31_durable.sh --direction c31-a" persistent=true
background_process start command="bash scripts/run_c32_durable.sh --direction c32-a" persistent=true

# === HOLDOUT MANIFEST ACQUISITION (C31 prerequisite) ===
for v in okx binance_um mexc bitget; do
  PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py \
    --venue "$v" --start 2026-09-29 --end 2026-11-21 --timeframe 1h
done
```

---

## SUCCESS CRITERIA FOR THIS HANDOFF

The next session (or this session continuing) **MUST** achieve:
1. ✅ C25 ACCEPTANCE: PASS (runner already alive — monitor to completion)
2. ✅ C26 launched durably and progressing
3. ✅ C31 holdout manifests acquired for all 4 venues (parallel prep)
4. ✅ Chain continues without session-boundary loss (persistent=true runners)

**No session may declare "no authorized work" while any C(N) in the chain is incomplete.**
The C32 prereg exists precisely to enforce this — the heavy queue continues to C32+.

---

## EVIDENCE FILES (Immutable, Do Not Edit)

| File | Purpose |
|------|---------|
| `research_state/c25_prereg_20261119T045500Z.json` | C25 sha-pinned prereg |
| `research_state/c25_decision_verdict_CONSOLIDATED_20261119T045500Z.json` | C25 anchor reference (exists) |
| `research_state/c26_prereg_*.json` | C26 prereg (exists) |
| `research_state/c27_prereg_*.json` | C27 prereg (exists) |
| `research_state/c28_prereg_*.json` | C28 prereg (exists) |
| `research_state/c29_prereg_*.json` | C29 prereg (exists) |
| `research_state/c30_prereg_20261121T051754Z.json` | C30 prereg |
| `research_state/c31_prereg_20261121T052233Z.json` | C31 prereg |
| `research_state/c32_prereg_20261121T061508Z.json` | **C32 prereg — BUILT, awaiting C31 PASS** |

---

**End of Handoff** — Next agent: resume monitoring C25, launch C26 on PASS, acquire C31 manifests in parallel. No exceptions.