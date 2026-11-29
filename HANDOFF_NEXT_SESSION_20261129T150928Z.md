# DURABLE HANDOFF — NEXT AGENTIC WORK SESSION
**Timestamp:** 2026-11-29T15:09:28Z
**Repository:** CRASH-REBOUND-STRATEGY
**Session ID:** (this handoff survives session/turn boundaries)

---

## CURRENT STATE (authoritative as of timestamp above)

### Campaign Chain Status
| Campaign | Status | Blocking | Evidence |
|----------|--------|----------|----------|
| **C24** | ✅ **ACCEPTANCE: PASS** | — | `c24_decision_verdict_CONSOLIDATED_20261119T013154Z.json` exists |
| **C25** | 🔄 **IN FLIGHT (PENDING)** | C24 PASS | 47/64 cells done; 17 missing; runner ALIVE (4 jobs) |
| **C26** | ⏸ BLOCKED | C25 PASS | Prereg exists, no checkpoints |
| **C27** | ⏸ BLOCKED | C26 PASS | Prereg exists, no checkpoints |
| **C28** | ⏸ BLOCKED | C27 PASS | Prereg exists, no checkpoints |
| **C29** | ⏸ BLOCKED | C28 PASS | Prereg exists, no checkpoints |
| **C30** | ⏸ BLOCKED | C29 PASS | Prereg exists, no checkpoints |
| **C31** | ⏸ BLOCKED | C30 PASS | Prereg exists, no checkpoints |
| **C32** | ⏸ BLOCKED | C31 PASS | Prereg exists (`c32-a` next_venue_replication), no checkpoints |

### C25 Detail (the bottleneck)
- **Runner:** ALIVE — PID 16118 with 4 workers (`--jobs 4 --resume`)
- **Progress:**
  - `cost_base` (fidelity anchor): **16/16** ✅
  - `cost_taker`: **16/16** ✅
  - `cost_taker_funding` (PRIMARY arm): **9/16** — 7 cells pending + 4 `UNAVAILABLE_FUNDING` (okx)
  - `cost_stress`: **6/16** — 10 cells pending
- **Missing cells (17 total):**
  - `cost_taker_funding/binance_um/2025`, `cost_taker_funding/binance_um/2026YTD`
  - `cost_taker_funding/mexc/2024`, `mexc/2025`, `mexc/2026YTD`
  - `cost_taker_funding/bitget/2025`, `bitget/2026YTD`
  - `cost_stress/binance_um/2025`, `binance_um/2026YTD`
  - `cost_stress/mexc/2023`, `mexc/2024`, `mexc/2025`, `mexc/2026YTD`
  - `cost_stress/bitget/2023`, `bitget/2024`, `bitget/2025`, `bitget/2026YTD`
- **Draw floors:** 20k bootstrap / 20k permutation / 2k placebo / 2k strata — **NOT REDUCIBLE**
- **Gate output:** `C25 ACCEPTANCE: PENDING` (exit 0) — see `scripts/verify_c25_focus_campaign.py`

---

## MANDATORY NEXT ACTIONS (no-avoidance rule)

### 1. DO NOT STOP THE RUNNER
The C25 runner is **already running durably** with `persistent=true` via:
```bash
background_process start command="bash scripts/run_c25_durable.sh" persistent=true
```
It will survive session/turn boundaries. **Do not kill it.** It checkpoints every 500 permutation subsets (`C25_DRAW_CHUNK=500`) and resumes bit-identically.

### 2. WAIT FOR C25 ACCEPTANCE: PASS
Poll the gate until it prints `PASS`:
```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
```
Expected timeline: ~2-4 hours for remaining 17 cells at 4-way parallelism.

### 3. ONCE C25 PASS — LAUNCH C26 IMMEDIATELY (same session)
**No session may declare "no authorized work."** The chain is sequential and mandatory:
```bash
# C26 (intrabar-path fidelity)
PYTHONPATH=. .venv/bin/python scripts/build_c26_prereg.py --direction c26-a  # already done
background_process start command="bash scripts/run_c26_durable.sh" persistent=true

# C27 (next-venue replication - Bybit)
PYTHONPATH=. .venv/bin/python scripts/build_c27_prereg.py --direction c27-a  # already done
background_process start command="bash scripts/run_c27_durable.sh" persistent=true

# C28 (portfolio-level allocation)
PYTHONPATH=. .venv/bin/python scripts/build_c28_prereg.py --direction c28-a  # already done
background_process start command="bash scripts/run_c28_durable.sh" persistent=true

# C29 (strict temporal OOS holdout on archived window)
PYTHONPATH=. .venv/bin/python scripts/build_c29_prereg.py --direction c29-a  # already done
background_process start command="bash scripts/run_c29_durable.sh" persistent=true

# C30 (execution-realism stress)
PYTHONPATH=. .venv/bin/python scripts/build_c30_prereg.py --direction c30-a  # already done
background_process start command="bash scripts/run_c30_durable.sh" persistent=true

# C31 (forward-time holdout on newest never-scored window)
PYTHONPATH=. .venv/bin/python scripts/build_c31_prereg.py --direction c31-a  # already done
background_process start command="bash scripts/run_c31_durable.sh --direction c31-a" persistent=true

# C32 (next-venue replication beyond C27 - MANDATORY same-session successor)
PYTHONPATH=. .venv/bin/python scripts/build_c32_prereg.py --direction c32-a  # already done
background_process start command="bash scripts/run_c32_durable.sh --direction c32-a" persistent=true
```

Each campaign **must** run its acceptance gate to `PASS` before the next launches:
```bash
PYTHONPATH=. .venv/bin/python scripts/verify_cXX_focus_campaign.py [--direction cXX-a]
```

### 4. GUARDRAILS (enforced by gates — do not bypass)
- **No reduced draws** — 20k/20k/2k/2k floors are hard minimums
- **No signal-path drift** — frozen at C24/C25/C26/C31 sentinel (drift = FAIL)
- **No synthetic data** — real exchange USDT-perp only; `okx = UNAVAILABLE_FUNDING` (never zero-filled)
- **No cross-venue relabeling** — `is_hyperliquid_venue_data=false` always
- **No smoke artifacts** — full inference every cell
- **Anchor reproduction mandatory** — fidelity arm must reproduce prior primary within ±1.0 PnL
- **Artifacts immutable** — never edit completed campaign outputs

---

## VERIFICATION COMMANDS (run at session start)
```bash
# 1. Confirm C25 runner alive
bash scripts/status_c25.sh

# 2. Check gate status
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py

# 3. If C25 PASS, check C26 gate
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py --direction c26-a
# ... and so on down the chain
```

---

## ESCALATION: IF RUNNER DIES
If `status_c25.sh` shows `RUNNER: NOT ALIVE`:
```bash
# Relaunch durably (checkpoints resume automatically)
background_process start command="bash scripts/run_c25_durable.sh" persistent=true
```
The `--resume` flag and draw checkpoints (`research_state/c25_draw_ckpts/`) guarantee no work loss.

---

## CONTACT / CONTEXT
This handoff is **durable** — it persists across session/turn boundaries. The next agentic session **must** read this file first and continue from the explicit state above. No "exploration" or "orientation" phase is permitted: the bottleneck is identified, the runner is live, the chain is defined. Execute.

**End of handoff — 2026-11-29T15:09:28Z**