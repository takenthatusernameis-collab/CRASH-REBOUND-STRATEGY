# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-10T03:30:38Z
**Priority (inferred from repo name `CRASH-REBOUND-STRATEGY`):** produce decision-grade evidence that the crash-rebound edge (21h RSI<20 crash buys, +9%/50h exits, rebound shorts hedged with ETH — `research_state/strategy_spec.md`) is real, or provably underpowered, on real OKX/Binance-UM/MEXC/Bitget data — not parameter searches, not re-planning. The 283-day Hyperliquid full window is BLOCKED by public API retention (3796/6792 bars; `scripts/probe_hyperliquid_blocker.py`). The only unblocked path is the pre-registered **C25→C26→C27→C28-A→C29-A→C30-A→C31-A→C32-A** cascade.
**Single source of truth:** this `HANDOFF.md` only — the sole `HANDOFF*.md` file in the repo (all 10 pointer stubs deleted 2026-12-10T03:30Z; see Bottlenecks). Never create another handoff/snapshot, never pointerize this file. **Refresh in place by REPLACING stale state — do not append.**

---

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION
**Timestamp:** 2026-12-10T03:30:38Z

You are the next agentic work session for **CRASH-REBOUND-STRATEGY**. Do not explore or re-plan: the plan is pre-registered and the heavy C25 battery is already wired and RUNNING. Your single job: **keep the C25→C32-A cascade moving and never let it stall.** Most-relevant inferred task from the repo name + live state: the durable C25 runner is ALIVE (persistent parent + 4 workers rotated per cell, `--jobs 4 --resume`, ~96% CPU each on 4 saturated cores at the 2026-12-10T03:29:24Z probe — never trust hardcoded PIDs, re-probe), `C25 ACCEPTANCE: PENDING`, recomputing the `cost_taker_funding` cells removed for being below the 20k permutation floor plus the remaining `cost_stress` cells (`real_cells_remaining=16`, `skipped_unavailable_funding=8`, `draw_chunks_on_disk=68` — up from 67 at 03:27Z, so progress is real, in-flight `cost_stress_mexc_2023`). Keep it computing; do NOT relaunch/kill/add workers/add CPU work. Re-check on the armed 8h wakeup `wku_25e00bcc8001jYMNzIfhqBz3aa` due 2026-12-10T11:30:36Z (wakeups/cron do NOT survive into a fresh session — this session again inherited zero; re-arm one every session before ending). The instant C25 prints PASS, launch C26 in the same session, then each successor only on its predecessor's PASS.

**Forbidden escapes — a session doing any of these HAS FAILED regardless of gate result:** re-planning/re-exploring instead of branching on `next_c25_action.sh`; launching C26–C32 before predecessor PASS; lowering floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata); SMOKE/synthetic/partial artifacts called evidence; busy-wait `sleep` loops; relaunching/duplicating an ALIVE runner; editing a prereg to force PASS; a second handoff snapshot or pointerizing this file; stealing CPU from an ALIVE runner with heavy session work; editing runner code while it is ALIVE (running workers hold imported code; a mid-flight edit cannot help and risks the resume path); ending without (a) an armed next pacing wakeup, (b) `session_gate.py` at 21/21 checks passed, and (c) this file refreshed in place with a fresh UTC timestamp. `PENDING` is not done; `FAIL` is a hard stop. The C24 d15 fidelity anchor must remain exact.

**Mandatory entry point — run before any other work:**
```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
bash scripts/next_c25_action.sh
PYTHONPATH=. .venv/bin/python scripts/session_gate.py
bash scripts/check_c25_anchor.sh
```
Fresh CI has no `.venv` (gitignored) — expected and self-healing: `scripts/run_c25_durable.sh` bootstraps it via `scripts/bootstrap_env.sh`. Never a blocker, never a reason to idle.

**Binding evidence / anti-avoidance:** done-gate is `scripts/session_gate.py` (required **21/21 checks passed**, re-verified 2026-12-10T03:29Z this turn; Phase O timestamp `2026-11-13T23:38:47Z`); real-artifact verifier is `scripts/verify_campaign_evidence.py`; Hyperliquid blocker proof is `scripts/probe_hyperliquid_blocker.py`. Never relabel exploratory/partial/synthetic/underpowered artifacts as performance evidence. `session_gate.py` certifies only the Phase G–S chain — 21/21 alone is NOT campaign completion; the Completion Contract below also requires advancing the live branch.

---

## BRANCH EXACTLY ON `next_c25_action.sh`
1. **`RESUME_C25`** (runner NOT ALIVE): launch once — `background_process start command="bash scripts/run_c25_durable.sh" persistent=true` — then re-arm wakeup, refresh this file, end. No relaunch if already alive, no C26+, no busy-wait.
2. **`NONE_RUNNER_ALIVE`** (current branch, 2026-12-10T03:29:24Z): cheap checks only (`check_c25_anchor.sh`, `session_gate.py`), re-arm 8h wakeup, refresh this file, end. No exploration, no subagents burning CPU, no heavy work — the runner owns all 4 cores.
3. **`FIX_C25_INTEGRITY` / `P0_STOP_ANCHOR_MISMATCH`**: stop compute, fix only the exact failing condition, resume once. Never relax floors or edit the prereg.
4. **`C25 ACCEPTANCE: PASS`**: launch C26 immediately (campaign below), same session.

## LIVE STATE RE-DERIVED 2026-12-10T03:30:38Z
| Campaign | Status | Evidence / blocker | Next action |
|---|---|---|---|
| C24 | ✅ PASS | d15 consolidated verdict on disk | None |
| **C25** | 🔄 **RUNNER ALIVE** (persistent `run_c25_durable.sh`; workers `R` at ~96% CPU, elapsed 03:37 at 03:29Z probe, rotated again since 03:27Z — never trust hardcoded PIDs, re-probe) | `cost_base` 16/16, `cost_taker` 16/16 done at 20k floor; `cost_taker_funding` 8/16 (4 okx UNAVAILABLE_FUNDING, 4 done; 8 pending: binance_um 2024/2025/2026YTD, mexc 2024/2025/2026YTD, bitget 2025/2026YTD); `cost_stress` 8/16 (okx UNAVAILABLE_FUNDING, binance_um done; 8 mexc/bitget pending, `cost_stress_mexc_2023` in flight); `draw_chunks_on_disk=68` (67→68 this turn — progress proven, not stalled), `real_cells_remaining=16`, gate `PENDING`, `ANCHOR: OK` (okx 28469.71, binance_um 47613.34, mexc 38334.15, bitget 30234.50 EXACT, 16/16) | Keep runner computing; re-check on armed wakeup due 2026-12-10T11:30:36Z |
| C26–C32-A | 🚫 BLOCKED in strict order | C25 consolidated verdict missing; all 4 C31 holdout archives already on disk under `research_state/archives/` (`*_holdout_20260929_20261121`) — NO data acquisition blocks the cascade, do not re-run fetch scripts | Launch each only on predecessor PASS |

Missing C25 artifacts (`c25_decision_verdict_cost_stress_*.json`, `c25_decision_verdict_CONSOLIDATED_*.json`) are written only after all pending cells complete at floor. Pacing: probe prescribes **8h** (`wake_after=8h`, >6 cells left, ~1.6h/cell on `nproc=4` at `--jobs 4` saturation — slowness is genuine CPU-bound compute, not an idle/broken runner; adding workers cannot exceed 4 cores and risks checkpoints). This turn: runner ALIVE/saturated, anchor OK, 21/21 gate passed, chunks 67→68, no blocked sessions.

## NEXT FOCUS CAMPAIGN — heavy work, non-optional (future agents cannot skip this)
On each predecessor PASS, in the SAME session: launch the durable runner (persistent), wait via pacing wakeups (never busy-wait), then run its verifier and require PASS before successor. If a runner is already alive, never duplicate it.

| # | Launch (persistent) | Then verify (must print PASS) |
|---|---|---|
| 1. C26 | `bash scripts/run_c26_durable.sh` | `PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py` |
| 2. C27 | `bash scripts/run_c27_durable.sh` | `PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py` |
| 3. C28-A | `bash scripts/run_c28_durable.sh --direction c28-a` | `PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py --direction c28-a` |
| 4. C29-A | `bash scripts/run_c29_durable.sh --direction c29-a` | `PYTHONPATH=. .venv/bin/python scripts/verify_c29_focus_campaign.py --direction c29-a` |
| 5. C30-A | `bash scripts/run_c30_durable.sh --direction c30-a` | `PYTHONPATH=. .venv/bin/python scripts/verify_c30_focus_campaign.py --direction c30-a` |
| 6. C31-A | `bash scripts/run_c31_durable.sh --direction c31-a` | `PYTHONPATH=. .venv/bin/python scripts/verify_c31_focus_campaign.py --direction c31-a` |
| 7. C32-A | `bash scripts/run_c32_durable.sh --direction c32-a` | `PYTHONPATH=. .venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a` |

C28-A note: prior FAIL was zero-anchor (C27 venue_totals were zeros); re-running after a real C27 PASS is the fix — not a prereg edit. At every stage also re-run `session_gate.py` (21/21) and `verify_campaign_evidence.py`; a stage is done only when its verifier prints PASS on real artifacts at the 20k/20k/2k/2k floors.

## BOTTLENECKS REMOVED
1. **Handoff sprawl — DELETED this turn (2026-12-10T03:30Z):** the 10 pointer stubs (`HANDOFF_2026*.md`, `HANDOFF_NEXT_SESSION.md`, `AGENT_HANDOFF.md`, `INITIAL_TASK_MESSAGE.md`, `NEXT_SESSION_HANDOFF.md`) were audited clean of live state and referenced by no code (`scripts/`, `.github/workflows/` grep: zero references), yet made globbing `HANDOFF*` return 11 files and forced every session to spend steps disambiguating which file was authoritative — the exact multi-session inefficiency that earlier sessions papered over with pointer conversions. Deleted all 10; `HANDOFF.md` is now the only `HANDOFF*.md` on disk and `README.md` already points straight here. (Git history retains the stubs if ever needed.)
2. **Lost cross-session wakeup (re-armed this turn):** fresh sessions inherit zero wakeups/crons (verified again this turn: none pending). Prior arms were silently lost between sessions. Re-armed single 8h wakeup `wku_25e00bcc8001jYMNzIfhqBz3aa` due 2026-12-10T11:30:36Z; re-arming each session is a hard completion condition. The CI `*/5 * * * *` cron in `.github/workflows/main.yml` is backstop, not plan.
3. **Handoff bloat (removed earlier, rule kept):** append-only growth with stale PIDs/counts priced every session's context. Fixed: pruned, and the rule is now *replace, don't append*; PIDs/chunks are observed-at only, always re-probe.
4. **Dead runner + missing `.venv` on fresh CI (removed earlier):** `run_c25_durable.sh` self-bootstraps via `bootstrap_env.sh` and resumes from `research_state/c25_draw_ckpts/*` (per-cell skip-if-exists at `run_c25_cost_fidelity_campaign.py` `--resume`); resume is one documented probe branch, not a blocker.
5. **Sub-floor checkpoints (fixed earlier, still being recomputed):** 9 `cost_taker_funding` cells below the 20k permutation floor had checkpoints removed; runner recomputes them to floor. No floor relaxation, no forced PASS.
6. **Multi-session CPU churn (removed by contract):** on `NONE_RUNNER_ALIVE`, sessions do only probe→anchor→gate→re-arm→refresh→end. Heavy CPU belongs exclusively to the persistent runner; exploration/subagents/session compute while ALIVE steals cores and burns the job budget with zero cascade progress.
7. **C31 data (done):** all four holdout archives present with real data; no acquisition blocks C30/C31. Do not re-fetch.
8. **No dangling wiring (re-audited this turn):** `run_c25..c32_durable.sh`, `verify_c25..c32_focus_campaign.py`, `next_c25_action.sh`, `check_c25_anchor.sh`, `session_gate.py`, `bootstrap_env.sh`, `verify_campaign_evidence.py`, `probe_hyperliquid_blocker.py` all exist on disk. Runner code audited this turn for waste: per-cell census + chunked checkpointed draws under `--resume` are inherent to the preregistered battery — no safe speedup exists that does not risk the ALIVE runner, so none was attempted.
9. **Runner progress verified, not assumed (this turn):** persistent parent alive, 4 workers `R` at ~96% CPU with per-cell rotation, `draw_chunks_on_disk` 67→68 between the 03:27Z and 03:29Z probes. Remaining bottleneck is genuine CPU-bound C25 compute (16 cells on 4 cores) — removal = pacing + non-interference + cascade-on-PASS, all armed above. The predecessor-PASS gate is a prereg integrity requirement, not a defect; do not bypass it.

## COMPLETION CONTRACT
A session is complete only if ALL hold:
1. Live branch advanced correctly (alive runner preserved / dead runner resumed once / integrity failure fixed narrowly / successor launched only after predecessor PASS).
2. Pacing wakeup armed at the probe's `wake_after` (currently 8h; this turn `wku_25e00bcc8001jYMNzIfhqBz3aa`, due 2026-12-10T11:30:36Z) — a fresh session inherits none.
3. `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` ends at **21/21 checks passed** (Phase O `2026-11-13T23:38:47Z`), and this `HANDOFF.md` is refreshed in place (replaced state, fresh UTC timestamp) so the controller commits it as `project_progress`.

**END OF HANDOFF — 2026-12-10T03:30:38Z**
