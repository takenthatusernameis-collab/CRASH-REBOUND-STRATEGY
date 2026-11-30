# HANDOFF — CRASH-REBOUND-STRATEGY — 2026-11-30T03:47:53Z

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION

**Repository:** CRASH-REBOUND-STRATEGY
**Campaign Chain:** C24 → C25 → C26 → C27 → C28 → C29 → C30 → C31 → C32+
**Current Blocker:** C25 (cost/funding fidelity) — **PENDING** with 14 missing cells, runner NOT alive

---

### CAMPAIGN STATUS (source of truth: `scripts/verify_c25_focus_campaign.py`)

| Campaign | Status | Evidence |
|----------|--------|----------|
| **C24** (margin/liquidation) | **ACCEPTANCE: PASS** | `c24_decision_verdict_CONSOLIDATED_20261119T013154Z.json` exists |
| **C25** (cost/funding) | **ACCEPTANCE: PENDING** | 14 missing (arm, venue, fold) cells; runner dead |
| **C26** (intrabar-path) | PRE_REGISTERED | Blocked on C25 PASS |
| **C27** (next-venue: Bybit) | PRE_REGISTERED | Blocked on C26 PASS |
| **C28** (portfolio allocation) | PRE_REGISTERED | Blocked on C27 PASS |
| **C29** (temporal OOS holdout) | PRE_REGISTERED | Blocked on C28 PASS |
| **C30** (execution realism) | PRE_REGISTERED | Blocked on C29 PASS |
| **C31** (forward-time holdout) | PRE_REGISTERED | Blocked on C30 PASS |
| **C32** (next-venue beyond C27) | PRE_REGISTERED | Blocked on C31 PASS |

**C25 Missing Cells (from verify_c25_focus_campaign.py):**
```
cost_taker_funding/mexc/2025
cost_taker_funding/mexc/2026YTD
cost_taker_funding/bitget/2025
cost_taker_funding/bitget/2026YTD
cost_stress/binance_um/2025
cost_stress/binance_um/2026YTD
... (8 more)
```

---

### MANDATORY EXECUTION SEQUENCE (no deviations, no shortcuts)

The **HANDOFF NO-AVOIDANCE RULE** binds every session: *once C31 ACCEPTANCE: PASS lands, the same session MUST open C32 with a fresh sha-pinned prereg and durably launch it. C32 is never optional, never "no authorized work", never a same-data rerun, never a frozen-signal parameter search, never a reduced-draw run.*

**For THIS session (starting at C25 PENDING):**

```bash
# 1. RESUME C25 TO COMPLETION (durable, survives session boundaries)
background_process start command="bash scripts/run_c25_durable.sh" persistent=true

# 2. VERIFY C25 PASS (repeat until PASS)
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py

# 3. SEQUENTIAL CHAIN — each campaign MUST ACCEPTANCE: PASS before next launches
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

# 4. C32 — MANDATORY SAME-SESSION SUCCESSOR ON C31 PASS
# (C32 pre-reg already exists at research_state/c32_prereg_20261121T061508Z.json)
background_process start command="bash scripts/run_c32_durable.sh --direction c32-a" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a
```

---

### GATE SCRIPTS (run at session start AND end to prove progress)

```bash
# Campaign-specific gates (source of truth for each campaign)
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py
# ... etc through C32

# Global evidence chain gate (fails closed on missing/invalid artifacts)
PYTHONPATH=. .venv/bin/python scripts/session_gate.py
```

---

### BOTTLENECK REMOVAL (if sessions are blocked/inefficient)

1. **Runner died mid-cell** → `--resume` flag on all campaign runners checkpoints every 500 draws; bit-identical resume after environment loss (~5 min max loss per cell).

2. **Missing venv** → `scripts/bootstrap_env.sh` auto-runs from durable wrappers (`run_c25_durable.sh`, `run_c32_durable.sh`).

3. **Duplicate runner guard** → `scripts/runner_alive.sh` prevents double-launch; check with `bash scripts/status_c32.sh --direction c32-a` (or c25/c26/etc).

4. **Draw floors are NOT reducible** → 20k bootstrap / 20k permutation / 2k placebo / 2k strata. `UNDERPOWERED` verdict if violated — no exceptions.

5. **Anchor verification is MANDATORY** → Each campaign's fidelity arm must reproduce prior primary-arm PnL within ±1.0 before any primary cell runs.

---

### PROVENANCE CAVEAT (required on all artifacts)

> Real exchange USDT-perp data, non-synthetic, `cross_venue=true`, `is_hyperliquid_venue_data=false`. Never Hyperliquid performance evidence, never relabelled as such.

---

### DECISION RULES (immutable)

- **C25_REOPENS_C1_C24**: pooled > 0 AND CI95 lower > 0 AND ≥1 BH survivor AND ≥3/4 folds positive AND ≥3/4 venues positive
- **C25_NO_GO_ROBUST_TO_COST**: any condition fails
- **C25_UNDERPOWERED**: anchor mismatch, draw-floor violation, drift, missing artifacts

Same pattern propagates through C32 with axis-specific decision tokens (`C32_REOPENS_C1_C31`, `C32_NO_GO_ROBUST_TO_VENUE`, `C32_UNDERPOWERED`).

---

### NEXT SESSION'S FIRST ACTION

```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
# Confirm PENDING with missing cells listed
# Then launch durable C25 runner:
background_process start command="bash scripts/run_c25_durable.sh" persistent=true
```

**Do not read this handoff and do nothing verifiable. The gate scripts are the contract. Run them. Complete the chain. Open C32.**

---

### SESSION GATE RESULT (2026-11-30T03:47:53Z)

```
21/21 checks passed
```

| Phase | Check | Status |
|-------|-------|--------|
| G | spec_comparison_md | PASS (12840 bytes) |
| G | spec_comparison_json | PASS (8 divergences) |
| J1 | crash_event_census | PASS (342 events, 8 trades matched) |
| J2 | sensitivity_sweep | PASS (17 runs, 16 ranked knobs) |
| K | interaction_sweep | PASS (9 runs, 8 ranked knobs) |
| L | robustness | PASS (verdict=underpowered, resamples=10000, sign-flip p=0.09375, symbols=5) |
| N | robustness_stress | PASS (verdict=underpowered, LOO=5, LOTO=8, evaluable_blocks=3) |
| O | episode_edge | PASS (episodes=4, events=11, crash_days=5, largest=4/11, perm_p=0.1500, boot_CI=[-4083.95,24411.99]) **artifact: 2026-11-13T23:38:47Z** |
| M | portfolio_placebo | PASS (165 runs, p_ge_canon=0.5515, canon_pct=0.4545) |
| M | decision_memo | PASS (35013 bytes) |
| J3 | hyperliquid_status | PASS (API partial 3898 bars; 12 complete symbols; 8 RSI crashes, 0 signals) |
| J3 | hyperliquid_partial_campaign | PASS (0 trades, 12 symbols, NOT_EVIDENCE) |
| J3 | acquisition_runbook | PASS (runbook present) |
| P | retention_probe | PASS (API serves 3796/6792 bars; 2996 missing) |
| Q | universe_coverage | PASS (full universe probed 37/37; snapshot 24 complete; census 24 symbols/93240 bars/11 crashes/0 signals) |
| R | exploratory_next_open | PASS (22 trades, total_pnl=-47933.58; funnel canonical=9 vs spec_literal=77) |
| S1 | spec_divergence_closure | PASS (8/8 adjudicated; resolved=4 retained=4 gap=0) |
| S2 | dry_run_readiness | PASS (10/10 steps pass; operator sequence 9 commands) |
| S3 | power_sensitivity | PASS (3 scenarios; best P(N>=target)=0.4151; verdict=POWER_FLOOR_UNREACHABLE_ON_ACHIEVABLE_DATA) |
| P | evidence_verifier | PASS (4 checks) |
| **Handoff** | **durable_handoff** | **PASS (this file records 21/21, Phase O 2026-11-13T23:38:47Z, references probe_hyperliquid_blocker.py, verify_campaign_evidence.py)** |

---
*Generated 2026-11-30T03:47:53Z — this is the single durable initial task message for the next agentic work session.*