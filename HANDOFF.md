# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-10T20:21:34Z
**Priority (inferred from repo name `CRASH-REBOUND-STRATEGY`):** produce decision-grade evidence that the crash-rebound edge (21h RSI<20 crash buys at next open, +9%/50h exits, rebound shorts after +9% hedged with ETH — `research_state/strategy_spec.md`) is real, or provably underpowered, on real OKX/Binance-UM/MEXC/Bitget data — not parameter searches, not re-planning. The 283-day Hyperliquid full window is BLOCKED by public API retention (3796/6792 bars; `scripts/probe_hyperliquid_blocker.py`). The only unblocked path is the pre-registered **C25→C26→C27→C28-A→C29-A→C30-A→C31-A→C32-A** cascade.
**Single source of truth:** this `HANDOFF.md` only — re-audited this turn as the sole `HANDOFF*.md` on disk, `README.md` points straight here. Never create another handoff/snapshot, never pointerize this file. **Refresh in place by REPLACING stale state — do not append.**

---

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION
**Timestamp:** 2026-12-10T20:21:34Z

You are the next agentic work session for **CRASH-REBOUND-STRATEGY**. Do not explore or re-plan: the plan is pre-registered and the heavy C25 battery is already wired and RUNNING. Your single job: **keep the C25→C32-A cascade moving and never let it stall.** Most-relevant inferred task from the repo name + live state: the durable C25 runner is ALIVE (persistent `run_c25_durable.sh`, `background_process bgp_260b14d0d001775LLQVk6U4LNs`, coordinator Sl + 4 workers `R` at ~93% CPU on 4 saturated cores, load 5.91/6.20/6.01 — never trust hardcoded PIDs, re-probe), `C25 ACCEPTANCE: PENDING`, computing the `cost_taker_funding` cells recomputed to floor plus the remaining `cost_stress` cells (`real_cells_remaining=13`, `skipped_unavailable_funding=8`, `draw_chunks_on_disk=47` — proof of live progress, newest chunk `...cost_taker_funding_mexc_2024...chunk00016` at the 20:21:34Z probe, ~9 min/chunk cadence; `in_flight=cost_taker_funding_mexc_2024` — re-derive all counts, they move). Keep it computing; do NOT relaunch/kill/add workers/add CPU work. No pacing wakeup is inherited into a fresh session — re-arm one every session before ending (probe prescribes 8h; armed this session as `wku_2619d27cb001SAZesr4nMbTnNe`, due **2026-12-11T04:20:19Z**; a fresh session must arm its own).

**Forbidden escapes — a session doing any of these HAS FAILED regardless of gate result:** re-planning/re-exploring instead of branching on `next_c25_action.sh`; launching C26–C32 before predecessor PASS; lowering floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata); SMOKE/synthetic/partial artifacts called evidence; busy-wait `sleep` loops; relaunching/duplicating an ALIVE runner; editing a prereg to force PASS; a second handoff snapshot or pointerizing this file; stealing CPU from an ALIVE runner with heavy session work; editing runner code while it is ALIVE (running workers hold imported code; a mid-flight edit cannot help and risks the resume path — exception: `next_c25_action.sh` is never imported by the runner and may be fixed as in §BOTTLENECKS #10); spending cascade sessions on the stale remote `fix/*20261030` branches (§BOTTLENECKS #12); ending without (a) an armed next pacing wakeup, (b) `session_gate.py` at 21/21 checks passed, and (c) this file refreshed in place with a fresh UTC timestamp. `PENDING` is not done; `FAIL` is a hard stop. The C24 d15 fidelity anchor must remain exact.

**Mandatory entry point — run before any other work:**
```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
bash scripts/next_c25_action.sh
PYTHONPATH=. .venv/bin/python scripts/session_gate.py
bash scripts/check_c25_anchor.sh
```
Fresh CI has no `.venv` (gitignored) — expected and self-healing: `scripts/run_c25_durable.sh` bootstraps it via `scripts/bootstrap_env.sh`. Never a blocker, never a reason to idle.

**Binding evidence / anti-avoidance:** done-gate is `scripts/session_gate.py` (required **21/21 checks passed**, re-verified this turn 2026-12-10T20:21:34Z; Phase O timestamp `2026-11-13T23:38:47Z`); real-artifact verifier is `scripts/verify_campaign_evidence.py`; Hyperliquid blocker proof is `scripts/probe_hyperliquid_blocker.py`. Never relabel exploratory/partial/synthetic/underpowered artifacts as performance evidence. `session_gate.py` certifies only the Phase G–S chain — 21/21 checks passed alone is NOT campaign completion; the Completion Contract below also requires advancing the live branch.

---

## BRANCH EXACTLY ON `next_c25_action.sh`
1. **`RESUME_C25`** (runner NOT ALIVE): launch once — `background_process start command="bash scripts/run_c25_durable.sh" persistent=true` — then re-arm wakeup, refresh this file, end. No relaunch if already alive, no C26+, no busy-wait.
2. **`NONE_RUNNER_ALIVE`** (current branch, probe 2026-12-10T20:21:34Z): cheap checks only (`check_c25_anchor.sh`, `session_gate.py` nice'd — re-verified ANCHOR OK 16/16 EXACT + gate 21/21 checks passed this turn), re-arm 8h wakeup due 2026-12-11T04:20:19Z, refresh this file, end. No exploration, no subagents burning CPU, no heavy work — the runner owns all 4 cores.
3. **`FIX_C25_INTEGRITY` / `P0_STOP_ANCHOR_MISMATCH`**: stop compute, fix only the exact failing condition, resume once. Never relax floors or edit the prereg.
4. **`C25 ACCEPTANCE: PASS`** (probe then emits `LAUNCH_C26` / `NONE_C26_RUNNER_ALIVE` / `FIX_C26_INTEGRITY` / `PROBE_AND_LAUNCH_C27` on later passes): launch the successor immediately in the same session (campaign below), each only on its predecessor's PASS.

---

## LIVE STATE RE-DERIVED 2026-12-10T20:21:34Z
| Campaign | Status | Evidence / blocker | Next action |
|---|---|---|---|
| C24 | ✅ PASS | d15 consolidated verdict on disk | None |
| **C25** | 🔄 **RUNNER ALIVE** (persistent `run_c25_durable.sh`, `bgp_260b14d0d001775LLQVk6U4LNs`, coordinator + 4 workers `R` ~93% CPU, load 5.91/6.20/6.01 on 4 cores — never trust hardcoded PIDs, re-probe) | `cost_base` 16/16, `cost_taker` 16/16 done at 20k floor; `cost_taker_funding` real done pending mexc/binance_um/bitget 2024/2025/2026YTD (4 okx UNAVAILABLE_FUNDING skips); `cost_stress` real done pending mexc/bitget (okx UNAVAILABLE_FUNDING, binance_um done); `draw_chunks_on_disk=47` (newest `chunk00016` at 20:21:34Z probe, live writes continuing ~9 min/chunk), `real_cells_remaining=13`, `skipped_unavailable_funding=8`, `in_flight=cost_taker_funding_mexc_2024`, gate `PENDING`, `ANCHOR: OK` (okx 28469.71, binance_um 47613.34, mexc 38334.15, bitget 30234.50 EXACT, 16/16 — re-verified this turn), `session_gate.py` 21/21 checks passed (re-verified this turn, nice'd) | Keep runner computing; re-check on armed wakeup due 2026-12-11T04:20:19Z |
| C26–C32-A | 🚫 BLOCKED in strict order | C25 consolidated/`cost_stress` verdict missing (written only after all pending cells complete at floor); all 4 C31 holdout archives already on disk under `research_state/archives/` (`*_holdout_20260929_20261121`: binance_um, bitget, mexc, okx — re-verified all 4 this turn) — NO data acquisition blocks the cascade, do not re-run fetch scripts | Launch each only on predecessor PASS |

Pacing: probe prescribes **8h** (`wake_after=8h`, >6 cells left, ~1.6h/cell on `nproc=4` at `--jobs 4` saturation — slowness is genuine CPU-bound compute, not an idle/broken runner; adding workers cannot exceed 4 cores and risks checkpoints). This turn: runner ALIVE/saturated, anchor OK, gate 21/21 checks passed, no blocked sessions (board re-read this turn: sole participant `main`, zero messages; no inherited wakeup/cron at start — re-armed above as `wku_2619d27cb001SAZesr4nMbTnNe` due 2026-12-11T04:20:19Z). Working tree clean at `git status` this turn except runner checkpoint writes under `research_state/c25_draw_ckpts/` — runner output, do not delete/edit/treat as blocker.

---

## NEXT FOCUS CAMPAIGN — heavy work, non-optional (future agents cannot skip this)
On each predecessor PASS, in the SAME session: launch the durable runner (persistent), wait via pacing wakeups (never busy-wait), then run its verifier and require PASS before successor. If a runner is already alive, never duplicate it. A stage is NOT done on launch alone — it is done only when its verifier prints PASS on real artifacts at the 20k/20k/2k/2k floors, `session_gate.py` still reads 21/21 checks passed, and this file is refreshed in place in the same session. Ending a session with a stage merely launched and no wakeup armed is a FAILED session.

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
1. **Handoff sprawl — re-audited clean this turn (2026-12-10T20:21:34Z):** `HANDOFF.md` is the only `HANDOFF*.md` on disk; `README.md` points straight here — no session may spend steps disambiguating authority again. Git history retains deleted stubs if ever needed.
2. **Lost cross-session wakeup (re-armed each session):** fresh sessions inherit zero wakeups/crons — verified again this turn (no wakeup/cron carried in at start, sole board participant, no peer session blocked). Re-arming a single 8h wakeup each session is a hard completion condition (armed this turn as `wku_2619d27cb001SAZesr4nMbTnNe` due 2026-12-11T04:20:19Z), and the CI `*/5 * * * *` cron in `.github/workflows/main.yml` (concurrency group `kilo-repository`, `cancel-in-progress: false` — no overlapping activations) is the durable backstop, not the plan.
3. **Handoff bloat/staleness (rule kept):** append-only growth with stale PIDs/counts priced every session's context. Fixed: pruned, and the rule is now *replace, don't append*; PIDs/chunks are observed-at only, always re-probe. This turn replaced the prior snapshot wholesale instead of appending (prior snapshot claimed `chunk00012` latest at ~19:54Z; this turn re-derived `chunk00016`/47 chunks at 20:21:34Z — stale-count copying is the exact failure this rule prevents).
4. **Dead runner + missing `.venv` on fresh CI (removed earlier):** `run_c25_durable.sh` self-bootstraps via `bootstrap_env.sh` and resumes from `research_state/c25_draw_ckpts/*` (per-cell skip-if-exists at `run_c25_cost_fidelity_campaign.py` `--resume`); resume is one documented probe branch, not a blocker.
5. **Sub-floor checkpoints (fixed earlier, still being recomputed):** 9 `cost_taker_funding` cells below the 20k permutation floor had checkpoints removed; runner recomputes them to floor. No floor relaxation, no forced PASS.
6. **Multi-session CPU churn (removed by contract):** board re-read this turn shows exactly one participant (`main`, zero messages) and exactly one C25 runner (persistent `bgp_260b14d0d001775LLQVk6U4LNs`) — no peer session is blocked or competing; this session spawned zero subagents. On `NONE_RUNNER_ALIVE`, sessions do only probe→anchor→gate→re-arm→refresh→end. Heavy CPU belongs exclusively to the persistent runner; exploration/subagents/session compute while ALIVE steals cores and burns the job budget with zero cascade progress.
7. **C31 data (done):** all four holdout archives present with real data; no acquisition blocks C30/C31. Do not re-fetch.
8. **No dangling wiring (re-audited this turn):** `run_c25..c32_durable.sh`, `verify_c25..c32_focus_campaign.py`, `next_c25_action.sh`, `check_c25_anchor.sh`, `session_gate.py`, `bootstrap_env.sh`, `verify_campaign_evidence.py` all exist on disk. Runner code audited for waste: per-cell census + chunked checkpointed draws under `--resume` are inherent to the preregistered battery — no safe speedup exists that does not risk the ALIVE runner, so none was attempted.
9. **Runner progress verified, not assumed (this turn):** persistent parent alive, 4 workers `R` at ~93% CPU, load 5.91–6.54 on 4 cores across probes, `draw_chunks_on_disk` 46→47 this turn with fresh `chunk00015` (20:11Z) → `chunk00016` (by 20:21:34Z) writes (~9 min/chunk). Remaining bottleneck is genuine CPU-bound C25 compute (13 cells on 4 cores) — removal = pacing + non-interference + cascade-on-PASS, all armed above. The predecessor-PASS gate is a prereg integrity requirement, not a defect; do not bypass it.
10. **Stale `in_flight` probe signal — FIXED earlier, re-verified this turn:** `scripts/next_c25_action.sh` derives `in_flight` from newest-by-mtime; verified this turn `in_flight=cost_taker_funding_mexc_2024` at the 20:21:34Z probe. Do not revert to alphabetical order. This script is session-entry only and never imported by the ALIVE runner.
11. **Duplicate-runner risk (guarded):** `run_c25_durable.sh` refuses a second runner via `scripts/runner_alive.sh`; the probe's `NONE_RUNNER_ALIVE` branch forbids relaunch. Exactly one runner cohort observed this turn.
12. **Stale remote branches de-bottlenecked by classification (this turn):** `origin/fix/campaign-fixture-provenance-20261030` (PR #1 MERGED via squash — its 6 commits are not ancestors of `main`, which is 5005 commits ahead) and `origin/fix/campaign-integrity-and-exposure-accounting-20261030` (11 commits, no PR, also 2026-10-30) are six-week-old side branches, NOT blocked sessions and NOT on the C25→C32-A critical path. Removed as a bottleneck by forbidding cascade sessions from merging/re-litigating them (see Forbidden escapes); revisit only after C32-A closeout, if ever. No branch was deleted or merged this turn — that decision is explicitly deferred, not forgotten.
13. **This turn (2026-12-10T20:21:34Z):** `next_c25_action.sh` → `NONE_RUNNER_ALIVE` (probe 20:21:34Z), anchor EXACT 16/16, session_gate 21/21 checks passed, wakeup armed (`wku_2619d27cb001SAZesr4nMbTnNe`) for 2026-12-11T04:20:19Z, this file replaced in place. Zero subagents, zero heavy session work (all session python `nice -n 19`), runner untouched, verified all C26–C32-A wiring + all 4 C31 holdout archives already in place so no successor stage can stall on missing scripts/data.

---

## COMPLETION CONTRACT
A session is complete only if ALL hold:
1. Live branch advanced correctly (alive runner preserved / dead runner resumed once / integrity failure fixed narrowly / successor launched only after predecessor PASS).
2. Pacing wakeup armed at the probe's `wake_after` (currently 8h; armed this turn as `wku_2619d27cb001SAZesr4nMbTnNe`, due 2026-12-11T04:20:19Z) — a fresh session inherits none.
3. `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` ends at **21/21 checks passed** (Phase O `2026-11-13T23:38:47Z`), and this `HANDOFF.md` is refreshed in place (replaced state, fresh UTC timestamp) so the controller commits it as `project_progress`.

**END OF HANDOFF — 2026-12-10T20:21:34Z**
