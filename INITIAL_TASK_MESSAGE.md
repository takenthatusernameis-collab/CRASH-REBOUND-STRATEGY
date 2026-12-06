# INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION — 2026-12-06T22:49:33Z

**Repository:** CRASH-REBOUND-STRATEGY — quantitative crash-rebound strategy validation pipeline.
**Objective:** Produce decision-grade evidence on the full 283-day window via the pre-registered C25→C32 cascade. The Hyperliquid full-window is BLOCKED by public API retention (max 3796/6792 bars). The only unblocked path is the C25→C26→C27→C28-A→C29-A→C30-A→C31-A→C32-A cascade on real OKX/Binance/MEXc/Bitget data.

---

## LIVE STATE RE-DERIVED AT 2026-12-06T22:49:33Z

| Campaign | Status | Evidence / Blocker | Required Next Action |
|----------|--------|-------------------|---------------------|
| C24 | ✅ PASS | C24 d15 consolidated verdict exists | None |
| **C25** | 🔄 **RUNNER ALIVE (4 workers, pid 3040, `R` state, recomputing 16 real cells)** | **Persistent runner (parent PID 3040, workers rotated per cell, `--jobs 4 --resume`); `cost_base` 16/16 & `cost_taker` 16/16 done; `cost_taker_funding` 8/16 real done (8 pending: binance_um 2024/2025/2026YTD, mexc 2024/2025/2026YTD, bitget 2025/2026YTD), `cost_stress` 8/16 real done (8 mexc/bitget remaining), `draw_chunks_on_disk=35`, `in_flight=cost_stress_mexc_2023`, `real_cells_remaining=16`, `skipped_unavailable_funding=8`, gate `C25 ACCEPTANCE: PENDING`, anchor `ANCHOR: OK`** | Let the persistent runner continue computing; re-check on the armed 8h pacing. Do NOT relaunch, add workers, or busy-wait. |
| C26 | 🚫 BLOCKED | C25 consolidated verdict missing | Launch on C25 PASS |
| C27 | 🚫 BLOCKED | C26 not PASS | Launch on C26 PASS |
| C28-A | 🚫 BLOCKED | C27 not PASS (prior FAIL was zero-anchor; re-run after real C27 PASS) | Launch on C27 PASS |
| C29-A | 🚫 BLOCKED | C28-A not PASS | Launch on C28-A PASS |
| C30-A | 🚫 BLOCKED | C29-A not PASS; all four holdout archives on disk | Launch on C29-A PASS |
| C31-A | 🚫 BLOCKED | C30-A not PASS; all four C31 holdout archives verified present | Launch on C30-A PASS |
| C32-A | 🚫 BLOCKED | C31-A not PASS | Launch on C31-A PASS |

**C25 Gate:** `C25 ACCEPTANCE: PENDING` — pending until the remaining 16 cells complete AND pass floors.
**C25 Anchor:** `ANCHOR: OK` — all 16 `cost_base` cells reproduce C24 d15 exactly.
**Pacing:** Probe prescribes **8h** re-check (`wake_after=8h`, >6 cells left; 4 saturated cores at ~1.6 h/cell). **Next re-check due ~2026-12-07T06:49:33Z.**
**Session Gate:** 21/21 checks passed — DONE (Phase O timestamp `2026-11-13T23:38:47Z`).

---

## MANDATORY ENTRY POINT — RUN THESE BEFORE ANY OTHER WORK

```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
bash scripts/next_c25_action.sh
PYTHONPATH=. .venv/bin/python scripts/session_gate.py
bash scripts/check_c25_anchor.sh
```

---

## BRANCH EXACTLY ON `next_c25_action.sh` OUTPUT

**Current output: `ACTION: NONE_RUNNER_ALIVE`**

→ The durable C25 runner is ALIVE and computing (4 workers, all `R`).
→ **Do NOT** relaunch, kill, start C26-C27, or add CPU work.
→ **Cheap checks only:** `bash scripts/check_c25_anchor.sh ; PYTHONPATH=. .venv/bin/python scripts/session_gate.py`
→ **Then END the session cleanly**, after scheduling the pacing re-check at the probe's `wake_after` (8h).

---

## NEXT FOCUS CAMPAIGN (HEAVY WORK, NON-OPTIONAL — FUTURE AGENTS CANNOT SKIP THIS)

Once `next_c25_action.sh` reports `C25 ACCEPTANCE: PASS`, launch the cascade in strict predecessor order, each gated on the prior campaign's PASS:

1. `background_process start command="bash scripts/run_c26_durable.sh" persistent=true` → `PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py`
2. `background_process start command="bash scripts/run_c27_durable.sh" persistent=true` → `PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py`
3. `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` → `PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py --direction c28-a`
4. `background_process start command="bash scripts/run_c29_durable.sh --direction c29-a" persistent=true` → `PYTHONPATH=. .venv/bin/python scripts/verify_c29_focus_campaign.py --direction c29-a`
5. `background_process start command="bash scripts/run_c30_durable.sh --direction c30-a" persistent=true` → `PYTHONPATH=. .venv/bin/python scripts/verify_c30_focus_campaign.py --direction c30-a`
6. `background_process start command="bash scripts/run_c31_durable.sh --direction c31-a" persistent=true` → `PYTHONPATH=. .venv/bin/python scripts/verify_c31_focus_campaign.py --direction c31-a`
7. `background_process start command="bash scripts/run_c32_durable.sh --direction c32-a" persistent=true` → `PYTHONPATH=. .venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a`

**Critical:** If a durable runner is already alive, do NOT duplicate it; monitor its status script and verify only after completion. **C28-A must be (re-)run only after C27 PASS** — a prior C28-A FAIL was an anchor mismatch (C27 venue_totals were zeros); the re-run after a real C27 PASS is the fix, not a prereg edit.

---

## COMPLETION CONTRACT (SESSION IS COMPLETE ONLY IF ALL THREE ARE DONE)

1. **Advance the live branch correctly:** Preserve the alive runner (current branch: `ACTION: NONE_RUNNER_ALIVE` — do nothing but cheap checks).
2. **Schedule the pacing re-check** at the probe's `PACING wake_after` (currently **8h**, due **~2026-12-07T06:49:33Z**):
   ```bash
   schedule_wakeup prompt="Re-derive C25 state with next_c25_action.sh; if C25 PASS launch C26 cascade; if still PENDING do cheap checks and re-arm 8h wakeup" delay="8h" reason="C25 8h pacing re-check"
   ```
   A new session inherits **zero** wakeups; skipping this stalls the cascade.
3. **End with `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` reporting 21/21 checks passed**, then rewrite `HANDOFF.md` with a fresh UTC timestamp and re-derived state. The controller commits the working-tree refresh as the meaningful `project_progress` change.

---

## ANTI-AVOIDANCE RULES (BINDING)

- `PENDING` is not done. `FAIL` is a hard stop.
- A session may NOT idle, substitute parameter searches, reduce draw floors, create SMOKE artifacts, or declare completion while the required heavy battery remains incomplete.
- Floors are **20k bootstrap / 20k permutation / 2k placebo / 2k strata**; C24 d15 fidelity anchor must remain exact.
- The durable runner is checkpoint-resume-safe and continues across sessions without intervention; read `bash scripts/status_c25.sh` for live PIDs — do not hardcode PIDs.
- Compute-bound is NOT idle: `nproc=4`, runner uses `--jobs 4` (4 saturated workers). Adding workers or restarting risks the in-flight checkpoint and cannot exceed 4 cores — do NOT do it.
- C31 holdout-data acquisition is COMPLETE; all four archives present with real data. Do NOT re-run fetch scripts.

---

**THIS IS THE ONLY DURABLE INITIAL TASK MESSAGE.** All other handoff-named files (`AGENT_HANDOFF.md`, `HANDOFF_NEXT_SESSION.md`, `NEXT_SESSION_HANDOFF.md`, `HANDOFF_*.md`) are pointers with no campaign state and are superseded on any disagreement. The single source of truth is `HANDOFF.md` — but this file carries the actionable initial task for the next agentic session.

**END OF INITIAL TASK MESSAGE — 2026-12-06T22:49:33Z**