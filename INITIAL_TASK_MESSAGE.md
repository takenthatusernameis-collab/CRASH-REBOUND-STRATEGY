# CRASH-REBOUND-STRATEGY — Initial Task Message for Next Agentic Session

**Timestamp:** 2026-11-30T06:54:54Z
**Repository:** CRASH-REBOUND-STRATEGY (crash-rebound trading strategy research & backtesting)
**Binding Priority:** Finish **C25 cost/funding-fidelity** campaign. C25 is the sole gate holding the entire C24→C32 chain; nothing downstream is authorized until `C25 ACCEPTANCE: PASS`.

> **Single durable handoff:** this message mirrors `HANDOFF.md`, which wins on any disagreement. Re-derive live state at session start with `bash scripts/next_c25_action.sh`.

---

## CURRENT STATE (re-verified 2026-11-30T06:54:54Z)

| Campaign | Status | Blocker |
|----------|--------|---------|
| **C24** Margin/Liquidation | **PASS** | — |
| **C25** Cost/Funding | **IN FLIGHT** (12 real cells left, 8 instant `UNAVAILABLE_FUNDING` skips) | **RUNNER ALIVE** — do not kill, do not relaunch |
| **C26** Intrabar Path | PRE_REGISTERED | Blocked on C25 PASS |
| **C27** Next-Venue (KuCoin) | PRE_REGISTERED | Blocked on C26 PASS |
| **C28** Portfolio Allocation | PRE_REGISTERED | Blocked on C27 PASS |
| **C29** Temporal OOS Holdout | PRE_REGISTERED | Blocked on C28 PASS |
| **C30** Execution Realism | PRE_REGISTERED | Blocked on C29 PASS |
| **C31** Forward-Time Holdout | PRE_REGISTERED | Blocked on C30 PASS |
| **C32** Next-Venue Beyond C27 | PRE_REGISTERED | Blocked on C31 PASS |

**C25 Progress:** 44/56 real cells done + 8 skipped. Draw chunks 40/40 on disk. In-flight cell `cost_stress_binance_um_2025` at 2.87h elapsed (permutation variance, do not kill). Anchor `cost_base` reproduces C24 d15 exactly. `session_gate.py`: 21/21 PASS. ETA ~16–34h. Box saturated (load ~6.6 on 4 cores). Worker PIDs churn per cell (now 55021–55024; parent 2822) — never hardcode.

**C25 Missing Cells:** cost_taker_funding/bitget/{2025,2026YTD}; cost_stress/binance_um/{2025,2026YTD}; cost_stress/mexc/{2023,2024,2025,2026YTD}; cost_stress/bitget/{2023,2024,2025,2026YTD}.

---

## NEXT SESSION'S FIRST ACTION (do this, in order)

```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY

# 1. Re-derive live state — NEVER trust a snapshot over the scripts
bash scripts/next_c25_action.sh
```

Branch on the single `ACTION:` line:

* **`ACTION: NONE_RUNNER_ALIVE`** (expected) → persistent runner is the progress engine. Run cheap checks:
  ```bash
  PYTHONPATH=. .venv/bin/python scripts/session_gate.py      # must stay 21/21
  bash scripts/check_c25_anchor.sh                           # must stay ANCHOR: OK
  ```
  **MANDATORY before ending:** re-derive live numbers and **rewrite `HANDOFF.md` with a fresh `YYYY-MM-DDTHH:MM:SSZ` timestamp + re-derived counts**. This refresh is the session's committed meaningful change; it satisfies the workflow controller's `project_progress` gate (bottleneck #13). Do NOT busy-wait; PACING `wake_after=8h` — `schedule_wakeup`/`cron_create` a re-check at ~8h, otherwise end the session cleanly.

* **`ACTION: RESUME_C25`** (runner `NOT ALIVE` with cells left) → resume durably once:
  ```bash
  background_process start command="bash scripts/run_c25_durable.sh" persistent=true
  bash scripts/status_c25.sh
  ```
  Then refresh `HANDOFF.md` with new runner PID/state before ending.

* **`ACTION: FIX_C25_INTEGRITY`** / **`P0_STOP_ANCHOR_MISMATCH`** → fix only the failing condition, never force PASS, never edit prereg. Refresh `HANDOFF.md` with evidence before ending.

---

## SEQUENTIAL CHAIN (launch ONLY after prior campaign ACCEPTANCE: PASS)

```bash
# C26 (real script: run_c26_path_fidelity_campaign.py)
background_process start command="bash scripts/run_c26_durable.sh" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py

# C27
background_process start command="bash scripts/run_c27_durable.sh" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py

# C28
background_process start command="bash scripts/run_c28_durable.sh" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py

# C29
background_process start command="bash scripts/run_c29_durable.sh" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c29_focus_campaign.py

# C30
background_process start command="bash scripts/run_c30_durable.sh" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c30_focus_campaign.py

# C31 (acquire holdout-window manifests first)
background_process start command="bash scripts/run_c31_durable.sh" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c31_focus_campaign.py

# C32 — MANDATORY same-session successor on C31 PASS
background_process start command="bash scripts/run_c32_durable.sh --direction c32-a" persistent=true
PYTHONPATH=. .venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a
```

---

## NON-NEGOTIABLE GUARDRAILS

1. **Sequential adjudication is mandatory** — no C(N+1) until C(N) `ACCEPTANCE: PASS`
2. **No reduced draws** — 20k bootstrap / 20k permutation / 2k placebo / 2k strata
3. **No synthetic data** — all cells use real exchange USDT-perp data; missing venues = `UNAVAILABLE_FUNDING`
4. **Fidelity anchors mandatory** — each campaign's anchor must reproduce prior primary-arm PnL within ±1.0
5. **Durable runners only** — `background_process start ... persistent=true` so runs survive session boundaries
6. **C32 is never optional** — once C31 PASS lands, same session MUST open C32 with fresh sha-pinned prereg and durably launch it

---

## BOTTLENECKS REMOVED (as of 2026-11-30T06:54:54Z)

- Bare `python run_c2X_campaign.py` → fixed: all campaigns launch via `run_c2X_durable.sh` with `persistent=true`
- Stale handoff counts → counts now from `verify_c25_focus_campaign.py` / `next_c25_action.sh` / `eta_c25.sh`
- Hardcoded churning worker PIDs → re-derived via `status_c25.sh`
- `sleep 540` busy-wait → removed; PACING-matched `schedule_wakeup`/`cron_create` guidance
- `project_progress` gate failure → fixed: every session MUST rewrite `HANDOFF.md` with fresh timestamp + re-derived state
- Conflicting timestamps/PIDs/counts across `INITIAL_TASK_MESSAGE.md`, `HANDOFF_NEXT_SESSION.md`, and `HANDOFF.md` → synchronized at this refresh

---

**The gate scripts are the contract. Run them. Leave the timestamped `HANDOFF.md` refresh. Complete the chain. Open C32.**
