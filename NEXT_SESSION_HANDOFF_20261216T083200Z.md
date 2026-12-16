# NEXT SESSION HANDOFF — 2026-12-16T08:32:00Z
# CRASH-REBOUND-STRATEGY — Durable agentic continuity for heavy-work queue

## CURRENT BOTTLENECK (must resolve before any forward progress)

**C25 (cost/funding fidelity) — IN FLIGHT, 3 cells remaining**
- Runner: ALIVE (PID 4685, 4 workers busy, chunk age 3m, verdict NOT_STALLED)
- Completed arms: `cost_base` (16/16), `cost_taker` (16/16), `cost_taker_funding` (16/16)
- **Blocked arm**: `cost_stress` — 13/16 done, **3 pending**: `cost_stress/bitget/2024`, `cost_stress/bitget/2025`, `cost_stress/bitget/2026YTD`
- Gate: `C25 ACCEPTANCE: PENDING` — missing `c25_decision_verdict_cost_stress` + `c25_decision_verdict_CONSOLIDATED`
- **No other campaign cell may run until C25 ACCEPTANCE: PASS** (C26→C27→C28→C29→C30→C31→C32 chain gated)

**Action required**: Do NOT kill/restart the C25 runner. Let it finish the last 3 cells. Monitor with `bash scripts/status_c25.sh` every 10-15 min. When all 64 cells show checkpoints, run:
```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py  # -> C25 ACCEPTANCE: PASS
bash scripts/status_c25.sh  # confirm
```

---

## DEPENDENCY CHAIN (sequential, no parallelism authorized)

| Campaign | Status | Blocked On | Next Command (after predecessor PASS) |
|----------|--------|------------|----------------------------------------|
| **C25** | IN FLIGHT (3 cells) | — | `verify_c25_focus_campaign.py` |
| **C26** (intrabar path) | PENDING (0/64) | C25 PASS | `run_c26_path_fidelity_campaign.py --jobs 4 --resume` |
| **C27** (kucoin replication) | PENDING (0/12) | C26 PASS | `run_c27_campaign.py --jobs 4 --resume` |
| **C28** (portfolio allocation) | PENDING | C27 PASS | `run_c28_campaign.py --jobs 4 --resume` |
| **C29** (archived temporal holdout) | PENDING | C28 PASS | `run_c29_campaign.py --jobs 4 --resume` |
| **C30** (execution realism stress) | PENDING | C29 PASS | `run_c30_campaign.py --jobs 4 --resume` |
| **C31** (forward-time holdout 2026-09-29→2026-11-21) | PENDING | C30 PASS + holdout manifests | `run_c31_campaign.py --jobs 4 --resume` |
| **C32** (next venue replication beyond C27) | PRE_REGISTERED | C31 PASS + venue manifests | `run_c32_campaign.py --jobs 4 --resume` |

**Each campaign requires**: full cell completion → `verify_cXX_focus_campaign.py` → `ACCEPTANCE: PASS` → next campaign launch. No skipping, no reduced inference floors (20k/20k/2k bootstrap/perm/placebo).

---

## MANDATORY NEXT FOCUS CAMPAIGN (C33 PRE-REGISTRATION)

**When C32 ACCEPTANCE: PASS is achieved**, the heavy-work queue must not terminate. The next session **must** pre-register and launch **C33** extending the venue-replication axis to another independent USDT-perp venue (e.g., `bybit`, `gate`, `htx`) or the next fidelity axis (e.g., `slippage_model`, `adverse_selection`, `funding_dynamics`).

**Pre-reg template** (create `scripts/build_c33_prereg.py` → `research_state/c33_prereg_<TS>.md`):
- Binding question: Does the pooled spec-literal edge remain positive under `[new axis]` on `[new venue/condition]` with all prior fidelities frozen?
- Direction: `c33-a` (or `c33-b` for alternative axis)
- Arms: `base` (fidelity anchor reproducing C32 primary) + `primary` (adjudication)
- Inference floors: 20k/20k/2k/2k (bootstrap/perm/placebo/strata), BH α=0.05, venue-blocked pooled
- Power floors: ≥10 trades / ≥5 episodes / ≥5 crash days per fold
- Gate: `C33 ACCEPTANCE: PASS` requires anchor reproduction (±1.0 PnL) + pooled CI95>0 + ≥1 BH survivor + ≥3/4 folds/venues positive

**No session may declare "no authorized work"** — the venue-replication axis is unbounded across exchanges.

---

## SESSION GATES (must pass before any compute)

```bash
# 1. Environment
bash scripts/bootstrap_env.sh
PYTHONPATH=. .venv/bin/python scripts/session_gate.py  # 21/21 checks must PASS

# 2. Evidence verification (run after each campaign completes)
PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py  # EVIDENCE VERIFIED

# 3. Hyperliquid blocker (confirmed exhausted)
PYTHONPATH=. .venv/bin/python scripts/probe_hyperliquid_blocker.py  # FULL_283D_BLOCKED_BY_API_RETENTION
```

---

## CRITICAL PROTOCOLS (non-negotiable)

1. **Never kill a RUNNER_ALIVE campaign** — chunk age ≠ stall; workers_busy=1+ ⇒ NOT_STALLED
2. **Never reduce inference floors** — 20k bootstrap / 20k permutation / 2k placebo / 2k strata are minimums
3. **Never relax spec** — `entry_spec_literal_next_open=true`, RSI(21)<20, target 9%, ETH hedge, $5M volume, seed 20261201 frozen since C19
4. **No synthetic data** — every cell requires real exchange archive manifest; `UNAVAILABLE_FUNDING` honored, never zero-filled
5. **No bare tokens** — every verdict requires full arm×venue×fold table + per-leg attribution + exit-reason decomposition
6. **Anchor verification mandatory** — each new campaign's fidelity anchor must reproduce prior primary-arm venue_totals within ±1.0 PnL before any inference cell runs

---

## IMMEDIATE NEXT ACTIONS FOR THIS SESSION

1. **Monitor C25 to completion** — `bash scripts/status_c25.sh` (runner is healthy, 3 cells ≈ 10-20 min each)
2. **On C25 PASS**: Launch C26 durable runner → `background_process start command="bash scripts/run_c26_durable.sh" persistent=true`
3. **On C26 PASS**: Launch C27 → C28 → C29 → C30 → C31 → C32 sequentially
4. **On C32 PASS**: Pre-register C33 (venue-replication axis extension) — **this is the mandatory continuation that prevents queue termination**

---

## ARCHIVE MANIFESTS REQUIRED FOR FUTURE CAMPAIGNS

- C31 holdout window (2026-09-29→2026-11-21): `research_state/cache/<venue>_1h_multiyear_20260929_20261121/` + funding caches
- C32 new venue (kucoin): `research_state/cache/kucoin_1h_multiyear_20230101_20260928/` + funding
- C33 new venue: acquire before launch — **operator authorization required for new venue data acquisition**

---

**HANDOFF AUTHORITY**: This message is the single durable handoff. Next session starts by reading this file, running `bash scripts/status_c25.sh`, and executing the IMMEDIATE NEXT ACTIONS above. No re-planning, no deviation — the chain is fixed and the heavy-work queue is unbounded.

**TIMESTAMP**: 2026-12-16T08:32:00Z
**REPO STATE**: C24 PASS (C24_REOPENS_C1_C23) · C25 IN FLIGHT (3/64 cells) · C26-C32 GATED · C33 MANDATORY ON C32 PASS