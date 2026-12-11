# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-11T08:10:59Z
**Priority (inferred from repo name `CRASH-REBOUND-STRATEGY`):** produce decision-grade evidence that the crash-rebound edge (21h RSI<20 crash buys at next open, +9%/50h exits, rebound shorts after +9% hedged with ETH — `research_state/strategy_spec.md`) is real, or provably underpowered, on real OKX/Binance-UM/MEXC/Bitget data — not parameter searches, not re-planning. The 283-day Hyperliquid full window is BLOCKED by public API retention (`scripts/probe_hyperliquid_blocker.py`). The only unblocked path is the pre-registered **C25→C26→C27→C28-A→C29-A→C30-A→C31-A→C32-A** cascade.
**Single source of truth:** this `HANDOFF.md` only — re-audited this turn as the sole `HANDOFF*.md` on disk, `README.md` points straight here. Never create another handoff/snapshot, never pointerize this file. **Refresh in place by REPLACING stale state — do not append.** Exactly one live-state snapshot exists below (the `LIVE STATE` section); never copy its numbers into prose elsewhere — re-probe instead.

---

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION
**Timestamp:** 2026-12-11T08:10:59Z

You are the next agentic work session for **CRASH-REBOUND-STRATEGY**. Do not explore or re-plan: the plan is pre-registered and the heavy C25 battery is already wired. **Assume the C25 runner is DEAD until the probe proves otherwise** — a persistent runner does not survive job/VM replacement (proven this turn: prior handoff claimed ALIVE + a wakeup due 2026-12-11T05:18:21Z; at 08:02Z this fresh session inherited no runner, no wakeup/cron, no `.venv`, board sole participant `main`). Only on-disk checkpoints (`research_state/c25_draw_ckpts/`, `research_state/c25_ckpt_*.json`) survive. Your single job: **branch on `next_c25_action.sh` and keep the C25→C32-A cascade moving in the SAME session** — if `RESUME_C25`, launch the durable runner immediately this session (it self-bootstraps `.venv` and resumes from checkpoints; never end a session with a dead runner and only a wakeup armed).

**Forbidden escapes — a session doing any of these HAS FAILED regardless of gate result:** re-planning/re-exploring instead of branching on `next_c25_action.sh`; launching C26–C32 before predecessor PASS; lowering floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata); SMOKE/synthetic/partial artifacts called evidence; busy-wait `sleep` loops; relaunching/duplicating an ALIVE runner; editing a prereg to force PASS; a second handoff snapshot or pointerizing this file; stealing CPU from an ALIVE runner with heavy session work (while ALIVE, all session python must be `nice -n 19`, zero subagents); editing runner code while it is ALIVE (exception: `next_c25_action.sh`/`status_c25.sh` are session-entry probes never imported by the runner); spending cascade sessions on the stale remote `fix/*20261030` branches (see §BOTTLENECKS); ending without (a) launch-if-dead done same-session, (b) an armed next pacing wakeup, (c) `session_gate.py` at 21/21 checks passed, and (d) this file refreshed in place with a fresh UTC timestamp. `PENDING` is not done; `FAIL` is a hard stop. The C24 d15 fidelity anchor must remain exact.

**Mandatory entry point — run before any other work:**
```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
bash scripts/next_c25_action.sh
```
Fresh CI has no `.venv` (gitignored) — expected and self-healing: gate/anchor read `UNKNOWN (no venv)` in the probe, checkpoints still count, and `scripts/run_c25_durable.sh` bootstraps via `scripts/bootstrap_env.sh`. For the cheap checks, bootstrap first (`bash scripts/bootstrap_env.sh`), then `bash scripts/check_c25_anchor.sh` and `nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py`. Never a blocker, never a reason to idle.

**Binding evidence / anti-avoidance:** done-gate is `scripts/session_gate.py` (required **21/21 checks passed**; Phase O timestamp `2026-11-13T23:38:47Z`); real-artifact verifier is `scripts/verify_campaign_evidence.py`; Hyperliquid blocker proof is `scripts/probe_hyperliquid_blocker.py`. Never relabel exploratory/partial/synthetic/underpowered artifacts as performance evidence. `session_gate.py` certifies only the Phase G–S chain — 21/21 checks passed alone is NOT campaign completion; the Completion Contract below also requires advancing the live branch.

---

## LIVE STATE — single snapshot, re-derived 2026-12-11T08:10:59Z (re-probe; do not quote elsewhere)
| Campaign | Status | Evidence / blocker | Next action |
|---|---|---|---|
| C24 | ✅ PASS | d15 consolidated verdict on disk | None |
| **C25** | 🔄 **RESUMED THIS TURN** (was dead on fresh CI; launched persistent `bgp_2642578e5001JeyalgMLLkFF6F` via `bash scripts/run_c25_durable.sh`, confirmed ALIVE 08:09:27Z: coordinator Sl + 4 workers `R`, resumed cell `cost_taker_funding_mexc_2024`; a fresh session must re-probe — expect the runner dead again after job end and relaunch same-session) | Probe 08:07:43Z: `ACTION=RESUME_C25`, `C25 ACCEPTANCE: PENDING`, `C26 ACCEPTANCE: PENDING`, `real_cells_remaining=13`, `skipped_unavailable_funding=8`, `draw_chunks_on_disk=56`, `in_flight=cost_taker_funding_mexc_2024`; checkpoints `cost_base` 16/16, `cost_taker` 16/16, `cost_taker_funding` 11/16, `cost_stress` 8/16; anchor `ANCHOR: OK` EXACT 16/16 (okx 28469.71, binance_um 47613.34, mexc 38334.15, bitget 30234.50 — re-verified this turn); `session_gate.py` 21/21 checks passed (re-verified pre-launch this turn) | Next session: probe → launch-if-dead same-session → confirm ALIVE → re-arm wakeup (see pacing) → refresh this file → end |
| C26–C32-A | 🚫 BLOCKED in strict order | C25 consolidated verdict missing (written only after all pending cells complete at floor); all 4 C31 holdout archives already on disk under `research_state/archives/` (binance_um, bitget, mexc, okx `*_holdout_20260929_20261121` — re-verified this turn) — NO data acquisition blocks the cascade, do not re-run fetch scripts | Launch each only on predecessor PASS |

Pacing: probe prescribes **8h** (`wake_after=8h`, >6 cells left, ~1.6h/cell on `nproc=4` at `--jobs 4` saturation — slowness is genuine CPU-bound compute, not an idle/broken runner; adding workers cannot exceed 4 cores and risks checkpoints). This turn: fresh session inherited zero wakeups/crons/background processes (verified), sole board participant `main` with zero messages, no peer session blocked or competing. Armed this turn: wakeup `wku_26427b3f5001Duoi6Zc4JLgFt0` due **2026-12-11T16:10:53Z** (a fresh session inherits none and must arm its own; the CI `*/5 * * * *` cron in `.github/workflows/main.yml`, concurrency group `kilo-repository`, `cancel-in-progress: false`, is the durable backstop, not the plan). Working tree at handoff write: runner checkpoint/verdict rewrites under `research_state/` plus this file and the `status_c25.sh` probe fix — runner output, do not delete/edit/treat as blocker.

---

## BRANCH EXACTLY ON `next_c25_action.sh`
1. **`RESUME_C25`** (runner NOT ALIVE — the expected branch on every fresh job): launch once same-session — `background_process start command="bash scripts/run_c25_durable.sh" persistent=true` — confirm `RUNNER: ALIVE` via `bash scripts/status_c25.sh`, then re-arm wakeup, refresh this file, end. The durable script bootstraps `.venv` if missing and resumes from draw checkpoints. Never end with the runner still dead.
2. **`NONE_RUNNER_ALIVE`**: cheap checks only (`check_c25_anchor.sh`, `session_gate.py` nice'd), re-arm wakeup at the probe's `wake_after`, refresh this file, end. No exploration, no subagents burning CPU, no heavy work — the runner owns all 4 cores.
3. **`FIX_C25_INTEGRITY` / `P0_STOP_ANCHOR_MISMATCH`**: stop compute, fix only the exact failing condition, resume once. Never relax floors or edit the prereg.
4. **`C25 ACCEPTANCE: PASS`** (probe then emits `LAUNCH_C26` / `NONE_C26_RUNNER_ALIVE` / `FIX_C26_INTEGRITY` / `PROBE_AND_LAUNCH_C27` on later passes): launch the successor immediately in the same session (campaign below), each only on its predecessor's PASS.

---

## NEXT FOCUS CAMPAIGN — heavy work, non-optional (future agents cannot skip this)
On each predecessor PASS, in the SAME session: launch the durable runner (persistent), wait via pacing wakeups (never busy-wait), then run its verifier and require PASS before successor. If a runner is already alive, never duplicate it. A stage is NOT done on launch alone — it is done only when its verifier prints PASS on real artifacts at the 20k/20k/2k/2k floors, `session_gate.py` still reads 21/21 checks passed, and this file is refreshed in place in the same session. Ending a session with a stage merely launched and no wakeup armed is a FAILED session; ending with a dead runner unlaunched is equally FAILED.

| # | Launch (persistent) | Then verify (must print PASS) |
|---|---|---|
| 1. C26 | `bash scripts/run_c26_durable.sh` | `PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py` |
| 2. C27 | `bash scripts/run_c27_durable.sh` | `PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py` |
| 3. C28-A | `bash scripts/run_c28_durable.sh --direction c28-a` | `PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py --direction c28-a` |
| 4. C29-A | `bash scripts/run_c29_durable.sh --direction c29-a` | `PYTHONPATH=. .venv/bin/python scripts/verify_c29_focus_campaign.py --direction c29-a` |
| 5. C30-A | `bash scripts/run_c30_durable.sh --direction c30-a` | `PYTHONPATH=. .venv/bin/python scripts/verify_c30_focus_campaign.py --direction c30-a` |
| 6. C31-A | `bash scripts/run_c31_durable.sh --direction c31-a` | `PYTHONPATH=. .venv/bin/python scripts/verify_c31_focus_campaign.py --direction c31-a` |
| 7. C32-A | `bash scripts/run_c32_durable.sh --direction c32-a` | `PYTHONPATH=. .venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a` |

C28-A note: prior FAIL was zero-anchor (C27 venue_totals were zeros); re-running after a real C27 PASS is the fix — not a prereg edit. At every stage also re-run `session_gate.py` (21/21 checks passed) and `verify_campaign_evidence.py`; a stage is done only when its verifier prints PASS on real artifacts at the 20k/20k/2k/2k floors.

---

## BOTTLENECKS REMOVED
1. **Handoff sprawl — re-audited clean this turn:** `HANDOFF.md` is the only `HANDOFF*.md` on disk; `README.md` points straight here — no session may spend steps disambiguating authority again. Git history retains deleted stubs if ever needed.
2. **Stale "runner ALIVE forever" assumption — REMOVED this turn (2026-12-11T08:10:59Z):** the prior snapshot presented a persistent runner + armed wakeup as if they would greet the next session. Disproven on arrival: no background process, no wakeup/cron, no `.venv` (fresh VM). Rule replaced: *assume dead until probe proves alive; launch same-session on `RESUME_C25`; only checkpoints/verdicts on disk are durable.* Also removed: the prior file quoted two different wakeup IDs in different sections — now exactly one snapshot, one wakeup ID/due, everything else defers to a fresh probe. Rule kept: *replace, don't append*.
3. **Dead runner + missing `.venv` on fresh CI (removed earlier, exercised this turn):** `run_c25_durable.sh` self-bootstraps via `bootstrap_env.sh` and resumes from `research_state/c25_draw_ckpts/*` (per-cell skip-if-exists at `--resume`); this turn it resumed directly into `cost_taker_funding_mexc_2024`. Resume is one documented probe branch, not a blocker.
4. **Probe disagreement on in-flight cell — FIXED this turn:** `status_c25.sh` derived `in_flight` alphabetically (`ls | head -1` → permanently stale `cost_stress_mexc_2023`) while `next_c25_action.sh` used newest-by-mtime (`ls -t` → `cost_taker_funding_mexc_2024`), forcing sessions to reconcile two probes. `status_c25.sh` now uses `ls -t` identically; verified both probes agree this turn. Do not revert either probe to alphabetical order. Both scripts are session-entry only, never imported by the runner.
5. **Sub-floor checkpoints (fixed earlier, still being recomputed):** 9 `cost_taker_funding` cells below the 20k permutation floor had checkpoints removed; runner recomputes them to floor. No floor relaxation, no forced PASS.
6. **Multi-session CPU churn (removed by contract):** board re-read this turn shows exactly one participant (`main`, zero messages) — no peer session is blocked or competing; this session spawned zero subagents. On `NONE_RUNNER_ALIVE`, sessions do only probe→anchor→gate→re-arm→refresh→end. Heavy CPU belongs exclusively to the persistent runner; exploration/subagents/session compute while ALIVE steals cores and burns the job budget with zero cascade progress.
7. **C31 data (done):** all four holdout archives present with real data (`research_state/archives/*_holdout_20260929_20261121`); no acquisition blocks C30/C31. Do not re-fetch.
8. **No dangling wiring (re-audited this turn):** `run_c25..c32_durable.sh`, `verify_c25..c32_focus_campaign.py`, `next_c25_action.sh`, `check_c25_anchor.sh`, `session_gate.py`, `bootstrap_env.sh`, `verify_campaign_evidence.py` all exist on disk. Runner code audited for waste: per-cell census + chunked checkpointed draws under `--resume` are inherent to the preregistered battery — no safe speedup exists that does not risk the runner, so none was attempted.
9. **Stale remote branches de-bottlenecked by classification:** `origin/fix/campaign-fixture-provenance-20261030` (PR #1 MERGED via squash — its 6 commits are not ancestors of `main`, which is far ahead) and `origin/fix/campaign-integrity-and-exposure-accounting-20261030` (11 commits, no PR, also 2026-10-30) are six-week-old side branches, NOT blocked sessions and NOT on the C25→C32-A critical path. Removed as a bottleneck by forbidding cascade sessions from merging/re-litigating them (see Forbidden escapes); revisit only after C32-A closeout, if ever. No branch was deleted or merged — that decision is explicitly deferred, not forgotten.
10. **Duplicate-runner risk (guarded):** `run_c25_durable.sh` refuses a second runner via `scripts/runner_alive.sh`; the probe's `NONE_RUNNER_ALIVE` branch forbids relaunch.
11. **This turn (2026-12-11T08:10:59Z):** probe → `RESUME_C25`; bootstrapped venv, anchor EXACT 16/16, session_gate 21/21 checks passed (pre-launch, nice'd); fixed `status_c25.sh` in-flight derivation; launched persistent C25 runner (resumed `cost_taker_funding_mexc_2024`, 4 workers `R`, confirmed ALIVE); armed 8h pacing wakeup (ID/due in LIVE STATE only); replaced this file in place. Zero subagents, runner code untouched.

---

## COMPLETION CONTRACT
A session is complete only if ALL hold:
1. Live branch advanced correctly (dead runner relaunched same-session / alive runner preserved / integrity failure fixed narrowly / successor launched only after predecessor PASS).
2. Pacing wakeup armed at the probe's `wake_after` (see LIVE STATE for this turn's arming) — a fresh session inherits none.
3. `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` ends at **21/21 checks passed** (Phase O `2026-11-13T23:38:47Z`), and this `HANDOFF.md` is refreshed in place (replaced state, fresh UTC timestamp) so the controller commits it as `project_progress`.

**END OF HANDOFF — 2026-12-11T08:10:59Z**
