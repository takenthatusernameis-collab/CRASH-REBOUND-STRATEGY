# NEXT SESSION HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-11-29T12:48:00Z
**Repository:** CRASH-REBOUND-STRATEGY
**Session Objective:** Complete C25 campaign to unblock the C26→C32 adjudication chain

---

## CURRENT CAMPAIGN STATE (verified 2026-11-29T12:47Z)

| Campaign | Status | Cells Done/Total | Blockers |
|----------|--------|------------------|----------|
| **C24** | ✅ **PASS** (C24_REOPENS_C1_C23) | 80/80 | — |
| **C25** | 🔄 **IN FLIGHT** | 47/64 | **SOLE BOTTLENECK** — 17 cells pending |
| **C26** | ⏸️ PENDING | 0/64 | Blocked on C25 ACCEPTANCE: PASS |
| **C27** | ⏸️ PENDING | 0/12 | Blocked on C26 ACCEPTANCE: PASS |
| **C28** | ❌ FAIL | 0/32 | Fidelity anchor mismatch (needs C27 primary-arm PnL) |
| **C29** | ⏸️ PENDING | 0/32 | Blocked on C28 ACCEPTANCE: PASS |
| **C30** | ⏸️ PENDING | 0/32 | Blocked on C29 ACCEPTANCE: PASS |
| **C31** | ⏸️ PENDING | 0/32 | Blocked on C30 ACCEPTANCE: PASS |
| **C32** | ⏸️ PENDING | 0/32 | Blocked on C31 ACCEPTANCE: PASS |

---

## C25 DETAILED STATE (as of status_c25.sh)

**Arms progress:**
- `cost_base`: 16/16 ✅ (verdict present)
- `cost_taker`: 16/16 ✅ (verdict present)
- `cost_taker_funding`: 9/16 ⏳ (7 pending)
- `cost_stress`: 6/16 ⏳ (10 pending)

**In-flight draw chunks:** 17/40 (cost_stress_binance_um_2025)

**Missing cells (next 6 shown):**
1. `cost_taker_funding/binance_um/2025` — pending
2. `cost_taker_funding/binance_um/2026YTD` — pending
3. `cost_taker_funding/mexc/2024` — pending
4. `cost_taker_funding/mexc/2025` — pending
5. `cost_taker_funding/mexc/2026YTD` — pending
6. `cost_taker_funding/bitget/2025` — pending
...plus `cost_stress` for binance_um/mexc/bitget 2025/2026YTD

**Verdicts present:** `cost_base`, `cost_taker`, `cost_taker_funding`, `CONSOLIDATED`
**Verdict missing:** `cost_stress` (blocked on its 10 pending cells)

---

## IMMEDIATE ACTION REQUIRED

**Launch C25 durable runner to completion:**

```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
background_process start command="bash scripts/run_c25_durable.sh" persistent=true
```

This will resume from the 17 in-flight draw chunks and complete all 17 remaining cells. The runner uses `--resume` and `C25_DRAW_RESUME=1` (checkpoint every 500 draws) so it survives session/turn boundaries.

**Do NOT launch C26–C32** — they will hard-refuse to run until their upstream gate PASSes. The campaign runners enforce the sequential chain.

---

## SUCCESS CRITERIA FOR THIS SESSION

1. **C25 ACCEPTANCE: PASS** — all 64 cells complete, `c25_decision_verdict_cost_stress_*.json` and `c25_decision_verdict_CONSOLIDATED_*.json` written
2. **Verify C25 consolidated verdict** — run `bash scripts/status_c25.sh` and confirm `C25 ACCEPTANCE: PASS`
3. **Only then** — the next session can launch C26 (`bash scripts/run_c26_durable.sh`)

---

## CHAIN REACTION AFTER C25 PASS

Once C25 PASS is confirmed, the following become runnable **in strict sequence** (each must PASS before the next launches):

| Order | Campaign | Command | Cells |
|-------|----------|---------|-------|
| 1 | C26 | `bash scripts/run_c26_durable.sh` | 64 |
| 2 | C27 | `bash scripts/run_c27_durable.sh` | 12 (kucoin only) |
| 3 | C28 | `bash scripts/run_c28_durable.sh --direction c28-a` | 32 |
| 4 | C29 | `bash scripts/run_c29_durable.sh --direction c29-a` | 32 |
| 5 | C30 | `bash scripts/run_c30_durable.sh --direction c30-a` | 32 |
| 6 | C31 | `bash scripts/run_c31_durable.sh --direction c31-a` | 32 |
| 7 | C32 | `bash scripts/run_c32_durable.sh --direction c32-a` | 32 |

Each campaign: ~2–4 hours wall time at 4 jobs (20k/20k/2k draw floors). Use `persistent=true` for all.

---

## KEY FILES TO MONITOR

- `research_state/c25_decision_verdict_cost_stress_*.json` — appears when cost_stress arm completes
- `research_state/c25_decision_verdict_CONSOLIDATED_*.json` — updated when all arms done
- `research_state/c25_run_*.log` — runner logs (tee'd)
- `scripts/status_c25.sh` — authoritative status probe

---

## GUARDRAILS (NON-NEGOTIABLE)

- **No reduced draw floors** — 20k bootstrap / 20k permutation / 2k placebo / 2k strata are hard minimums
- **No synthetic data** — every cell requires real exchange USDT-perp data; missing venue data = UNAVAILABLE_FUNDING (never zero-filled)
- **Signal path frozen** — RSI(21)≤20, target 9%, rebound short 9%/48bars/40% stop, ETH hedge, volume sizing 1.25%/5M USD, gross cap 120%, entry next_open, seed 20261201, liquidation d15 (maint=14, buffer=1)
- **Artifacts immutable** — never edit completed campaign outputs
- **Sequential gates** — C26 refuses to run until C25 PASS; C27 refuses until C26 PASS; etc.

---

## IF C25 RUNNER DIES / SESSION ENDS

The durable runner checkpoints every 500 draws (`C25_DRAW_CHUNK=500`). To resume:

```bash
background_process start command="bash scripts/run_c25_durable.sh" persistent=true
```

It will pick up from the last completed draw chunk. Maximum work loss: ~5 minutes.

---

**This handoff is the single source of truth for the next session. No other work is authorized until C25 ACCEPTANCE: PASS.**