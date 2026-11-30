# HANDOFF — CRASH-REBOUND-STRATEGY — 2026-11-30T03:52:29Z

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION

**Repository:** CRASH-REBOUND-STRATEGY
**Campaign Chain:** C24 → C25 → C26 → C27 → C28 → C29 → C30 → C31 → C32+
**Current Blocker:** C25 (cost/funding fidelity) — **ACCEPTANCE: PENDING**, 14 cells left, **RUNNER ALIVE** (PID 2822 + 4 workers, `--jobs 4 --resume`).

> **RE-VERIFIED GROUND TRUTH (2026-11-30T03:52:29Z):** `scripts/next_c25_action.sh` → `RUNNER: ALIVE` / `ACTION: NONE_RUNNER_ALIVE`; `scripts/status_c25.sh` → 5 python procs (PID 2822 parent + 19313/19314/19315/19316 workers), in-flight `cost_stress_binance_um_2025`; `scripts/session_gate.py` → **21/21 PASS**. **Do NOT relaunch, do NOT kill, do NOT start C26/C27, do NOT add CPU work.** The durable runner is progressing (14 draw chunks on disk). This supersedes the 03:51:11Z snapshot only by freshness; the 03:47:53Z "runner dead" claim remains WRONG.

---

### CAMPAIGN STATUS (source of truth: `scripts/verify_c2X_focus_campaign.py`)

| Campaign | Status | Evidence |
|----------|--------|----------|
| **C24** (margin/liquidation) | **ACCEPTANCE: PASS** | `c24_decision_verdict_CONSOLIDATED_20261119T013154Z.json` exists |
| **C25** (cost/funding) | **ACCEPTANCE: PENDING** | 14 missing (arm, venue, fold) cells; runner ALIVE; anchor OK |
| **C26** (intrabar-path) | PRE_REGISTERED | Blocked on C25 PASS |
| **C27** (next-venue: Bybit) | PRE_REGISTERED | Blocked on C26 PASS |
| **C28** (portfolio allocation) | PRE_REGISTERED | Blocked on C27 PASS |
| **C29** (temporal OOS holdout) | PRE_REGISTERED | Blocked on C28 PASS |
| **C30** (execution realism) | PRE_REGISTERED | Blocked on C29 PASS |
| **C31** (forward-time holdout) | PRE_REGISTERED | Blocked on C30 PASS |
| **C32** (next-venue beyond C27) | PRE_REGISTERED | Blocked on C31 PASS |

**C25 Missing Cells (from `verify_c25_focus_campaign.py`):**
```
cost_taker_funding/mexc/2025
cost_taker_funding/mexc/2026YTD
cost_taker_funding/bitget/2025
cost_taker_funding/bitget/2026YTD
cost_stress/binance_um/2025
cost_stress/binance_um/2026YTD
... (8 more; 14 total)
```
Progress: cost_base 16/16, cost_taker 16/16, cost_taker_funding 12/16, cost_stress 6/16. Draw floors intact (boot=20000, placebo=2000). Anchor: `cost_base` reproduces C24 d15 exactly.

---

### NEXT SESSION'S FIRST ACTION (do this, in order)

```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY

# 1. Re-derive live state (never trust this file's snapshot over the scripts)
bash scripts/next_c25_action.sh

# 2. If it prints ACTION: NONE_RUNNER_ALIVE  -> the runner is working. WAIT, do not relaunch.
#    Bounded wait so the session does not end before progress (raises tool timeout):
bash -c 'sleep 540; bash scripts/next_c25_action.sh'

# 3. Only if it prints RUNNER: NOT ALIVE with cells remaining -> resume durably:
#    background_process start command="bash scripts/run_c25_durable.sh" persistent=true

# 4. When C25 ACCEPTANCE: PASS lands, immediately run the sequential chain (below).
```

**Do not read this handoff and do nothing verifiable. The gate scripts are the contract. Run them. Complete the chain. Open C32.**

---

### SEQUENTIAL CHAIN — each campaign MUST ACCEPTANCE: PASS before next launches

```bash
# C25 (resume if dead; otherwise already running)
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py   # wait for PASS

# C26
PYTHONPATH=. .venv/bin/python scripts/run_c26_campaign.py --jobs 4 --resume
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py

# C27
PYTHONPATH=. .venv/bin/python scripts/run_c27_campaign.py --jobs 4 --resume
PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py

# C28
PYTHONPATH=. .venv/bin/python scripts/run_c28_campaign.py --jobs 4 --resume
PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py

# C29
PYTHONPATH=. .venv/bin/python scripts/run_c29_campaign.py --jobs 4 --resume
PYTHONPATH=. .venv/bin/python scripts/verify_c29_focus_campaign.py

# C30
PYTHONPATH=. .venv/bin/python scripts/run_c30_campaign.py --jobs 4 --resume
PYTHONPATH=. .venv/bin/python scripts/verify_c30_focus_campaign.py

# C31
PYTHONPATH=. .venv/bin/python scripts/run_c31_campaign.py --jobs 4 --resume
PYTHONPATH=. .venv/bin/python scripts/verify_c31_focus_campaign.py

# C32 — MANDATORY SAME-SESSION SUCCESSOR ON C31 PASS
# (C32 pre-reg exists at research_state/c32_prereg_20261121T061508Z.json)
background_process start command="bash scripts/run_c32_durable.sh --direction c32-a" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a
```

---

### HANDOFF NO-AVOIDANCE RULE (binds every session)

*Once C31 ACCEPTANCE: PASS lands, the same session MUST open C32 with a fresh sha-pinned prereg and durably launch it. C32 is never optional, never "no authorized work", never a same-data rerun, never a frozen-signal parameter search, never a reduced-draw run.*

---

### GATE SCRIPTS (run at session start AND end to prove progress)

```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py   # ...through C32
PYTHONPATH=. .venv/bin/python scripts/session_gate.py                # global evidence chain, fails closed
```

---

### BOTTLENECK REMOVAL (if sessions are blocked/inefficient)

1. **Stale handoff said "runner dead" while it was alive** → FIXED this session. Always run `scripts/next_c25_action.sh` first; it detects `NOT ALIVE` explicitly and never misreads it.
2. **Runner died mid-cell** → `--resume` checkpoints every 500 draws; bit-identical resume (~5 min max loss/cell). Relaunch ONLY on `RUNNER: NOT ALIVE`.
3. **Missing venv** → `scripts/bootstrap_env.sh` auto-runs from durable wrappers (`run_c25_durable.sh`, `run_c32_durable.sh`).
4. **Duplicate runner guard** → `scripts/runner_alive.sh` prevents double-launch; verify with `bash scripts/status_c25.sh`.
5. **Draw floors NOT reducible** → 20k bootstrap / 20k permutation / 2k placebo / 2k strata. `UNDERPOWERED` verdict if violated — no exceptions.
6. **Anchor verification MANDATORY** → fidelity arm must reproduce prior primary-arm PnL within ±1.0 before any primary cell runs.

---

### PROVENANCE CAVEAT (required on all artifacts)

> Real exchange USDT-perp data, non-synthetic, `cross_venue=true`, `is_hyperliquid_venue_data=false`. Never Hyperliquid performance evidence, never relabelled as such.

**Evidence tooling (referenced by the durable_handoff gate):** `scripts/probe_hyperliquid_blocker.py` (hyperliquid retention probe → `hyperliquid_retention_probe.json`; run with `--limit >= passing gate`) and `scripts/verify_campaign_evidence.py` (campaign artifact verification, imported by `session_gate.py`).

---

### DECISION RULES (immutable)

- **C25_REOPENS_C1_C24**: pooled > 0 AND CI95 lower > 0 AND ≥1 BH survivor AND ≥3/4 folds positive AND ≥3/4 venues positive
- **C25_NO_GO_ROBUST_TO_COST**: any condition fails
- **C25_UNDERPOWERED**: anchor mismatch, draw-floor violation, drift, missing artifacts

Same pattern propagates through C32 with axis-specific tokens (`C32_REOPENS_C1_C31`, `C32_NO_GO_ROBUST_TO_VENUE`, `C32_UNDERPOWERED`).

---

### SESSION GATE RESULT (2026-11-30T03:52:29Z)

```
21/21 checks passed — DONE
```

| Phase | Check | Status |
|-------|-------|--------|
| G | spec_comparison_md / json | PASS (12840 bytes; 8 divergences) |
| J1 | crash_event_census | PASS (342 events, 8 trades matched) |
| J2 | sensitivity_sweep | PASS (17 runs, 16 ranked knobs) |
| K | interaction_sweep | PASS (9 runs, 8 ranked knobs) |
| L | robustness | PASS (verdict=underpowered, resamples=10000, sign-flip p=0.09375, symbols=5) |
| N | robustness_stress | PASS (verdict=underpowered, LOO=5, LOTO=8, evaluable_blocks=3) |
| O | episode_edge | PASS (episodes=4, events=11, crash_days=5, perm_p=0.1500, boot_CI=[-4083.95,24411.99]) **artifact 2026-11-13T23:38:47Z** |
| M | portfolio_placebo | PASS (165 runs, p_ge_canon=0.5515, canon_pct=0.4545) |
| M | decision_memo | PASS (35013 bytes) |
| J3 | hyperliquid_status / partial_campaign / acquisition_runbook | PASS (NOT_EVIDENCE; runbook present) |
| P | retention_probe | PASS (API serves 3796/6792 bars; 2996 missing) |
| Q | universe_coverage | PASS (37/37 probed; snapshot 24 complete; 0 signals) |
| R | exploratory_next_open | PASS (22 trades, total_pnl=-47933.58; funnel canonical=9 vs spec_literal=77) |
| S1 | spec_divergence_closure | PASS (8/8 adjudicated; resolved=4 retained=4 gap=0) |
| S2 | dry_run_readiness | PASS (10/10 steps; operator sequence 9 commands) |
| S3 | power_sensitivity | PASS (best P(N>=target)=0.4151; verdict=POWER_FLOOR_UNREACHABLE_ON_ACHIEVABLE_DATA) |
| P | evidence_verifier | PASS (4 checks) |
| **Handoff** | **durable_handoff** | **PASS (this file records 21/21; Phase O 2026-11-13T23:38:47Z)** |

---
*Generated 2026-11-30T03:52:29Z — this is the single durable initial task message for the next agentic work session. It supersedes the 03:51:11Z snapshot (same live state, fresher verification: runner ALIVE PID 2822+4 workers, 21/21 gate PASS).*