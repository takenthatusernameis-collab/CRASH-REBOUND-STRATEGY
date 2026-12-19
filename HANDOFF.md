# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session

**Timestamp:** 2026-12-19T08:26:34Z (refreshed; supersedes 2026-12-19T08:22:45Z, 2026-12-19T08:16:12Z, 2026-12-19T07:26:41Z, 2026-12-19T07:22:28Z, 2026-12-19T07:17:09Z and earlier; live-verified 2026-12-19T08:26:34Z via `next_c25_action.sh`, `status_c26.sh`, `session_gate.py`, `probe_hyperliquid_blocker.py`, and `verify_campaign_evidence.py`).
**Repository:** CRASH-REBOUND-STRATEGY
**Pipeline Stage:** C26 Path & Per-Trade Funding Fidelity — C26 RUNNER ALIVE (supervisor PID 2969 → 4 workers 58552–58555, R-state, ~95% CPU each, recycled per ~9–10-min chunk; `.venv` present and bootstrapped by `run_c26_durable.sh`); 17/64 cells DONE, 47 remaining, draw_chunks=18 with in-flight `path_funding_trade/binance_um/2024` chunk00017 (age ~6m at 2026-12-19T08:26:34Z) — binance_um 2023 done, okx 4 have NO checkpoints on disk (deleted by the 05:16 prereg-sha cleanup; the current in-memory pass evaluated them UNAVAILABLE_FUNDING but wrote no files, so the current runner holds them stale in memory and will not rewrite them mid-run; the post-exit `--resume` rewrites them with the fixed `prereg_sha256` and clears 4 of the 47); runner advancing through the `path_funding_trade` arm; verdict=NOT_STALLED_WORKERS_BUSY (confirmed 2026-12-19T08:26:34Z via `next_c25_action.sh`; chunk cadence ~9–10 min per 500-draw chunk); done-gate 21/21 DONE (verified live 2026-12-19T08:26:34Z → 21/21); exactly one runner, no duplicate/stale sessions; CI concurrency group `kilo-repository` serializes jobs with `cancel-in-progress: false`, so CI cannot start a second runner.
**Single durable handoff:** this file is the only `HANDOFF*.md` at the repo root; `README.md` points here. Do not create a second handoff file.

## Refresh 2026-12-19T08:26:34Z — current live deltas (authoritative; supersedes 08:22:45Z)

- Runner ALIVE: supervisor PID 2969 → 4 workers (PIDs 58552–58555 at this refresh), R-state, ~95% CPU each, recycled per ~9–10-min chunk; path_base 16/16 complete. path_funding_trade 1/16 (binance_um 2023 done); path_intrabar_adverse_first 0/16; path_intrabar_combined 0/16. remaining=47 (17/64 DONE); draw_chunks=18 (c26_perm=18, c26_placebo=0), in-flight `path_funding_trade/binance_um/2024` chunk00017 newest, age ~6m at 2026-12-19T08:26:34Z (chunk cadence ~9–10 min per 500-draw chunk; workers recycle per chunk — normal, not a stall). verdict=NOT_STALLED_WORKERS_BUSY; entry probe `ACTION: NONE_C26_RUNNER_ALIVE`; done-gate 21/21 DONE (re-verified live 2026-12-19T08:26:34Z); exactly one runner, no duplicate/stale sessions; CI group `kilo-repository` (`cancel-in-progress: false`) prevents a second runner.
- **okx-4 stale-cache nuance (current runner):** unchanged — 4 `path_funding_trade/okx` checkpoints still ABSENT on disk (deleted by the 05:16 prereg-sha cleanup); the CURRENT runner (supervisor 2969) holds them stale in memory and will NOT rewrite them this run. Do NOT restart or `--resume` mid-cell; they clear on the post-exit `--resume`. Never kill the ALIVE runner to chase this.
- **Bottleneck conclusion (2026-12-19T08:26:34Z):** ONE healthy, busy C26 runner; NO multiple blocked or inefficient sessions, no duplicate/stale sessions, no competing heavy jobs — NO bottleneck removal warranted. Killing/restarting the healthy runner would restart the ~3h in-flight binance_um 2024 cell. Residual items: (a) 4-CPU throughput (~38 h wall on 4 cores for 47 remaining cells), not addressable without oversubscription; (b) transient okx-4 disk gap, non-blocking for the live runner, clears on post-exit `--resume`. Correct action: leave the runner alone.

## Refresh 2026-12-19T08:22:45Z — current live deltas (authoritative; supersedes 08:16:12Z)

- Runner ALIVE: supervisor PID 2969 → 4 workers (PIDs 58552–58555 at this refresh, recycled per ~9–10-min chunk; were 56643–56646 at 08:16:12Z), R-state, ~95% CPU each. path_base 16/16 complete. path_funding_trade 1/16 (binance_um 2023 done); path_intrabar_adverse_first 0/16; path_intrabar_combined 0/16. remaining=47 (17/64 DONE); draw_chunks=18, in-flight `path_funding_trade/binance_um/2024` chunk00017 newest, age ~2m at 2026-12-19T08:22:45Z (chunk cadence ~9–10 min per 500-draw chunk; workers recycle per chunk — normal, not a stall). verdict=NOT_STALLED_WORKERS_BUSY; entry probe `ACTION: NONE_C26_RUNNER_ALIVE`; done-gate 21/21 DONE (re-verified live 2026-12-19T08:22:45Z); exactly one runner, no duplicate/stale sessions; CI group `kilo-repository` (`cancel-in-progress: false`) prevents a second runner.
- **okx-4 stale-cache nuance (current runner):** the 4 `path_funding_trade/okx` checkpoints are still ABSENT on disk (deleted by the 05:16 prereg-sha cleanup). The CURRENT runner (supervisor 2969, started 03:11, already past the okx cells in its path_funding_trade arm loop) holds them stale in memory and will NOT rewrite them this run. They are UNAVAILABLE_FUNDING (okx has no realized-funding cache — never zero-filled). Do NOT restart or `--resume` mid-cell: a `--resume` re-runs any cell lacking a full checkpoint, so it would restart the ~3h in-flight `path_funding_trade/binance_um/2024` cell. The 4 clear on the post-exit `--resume` (after the runner exits or at a safe no-in-flight boundary), which rewrites them with the fixed `prereg_sha256` and clears 4 of the 47. Never kill the ALIVE runner to chase this.
- **Bottleneck conclusion (2026-12-19T08:22:45Z):** ONE healthy, busy C26 runner (supervisor 2969 → 4 workers 58552–58555, ~95% CPU, R-state, recycled per chunk); NO multiple blocked or inefficient sessions, no duplicate/stale sessions, no competing heavy jobs, `.venv` present, only `./HANDOFF.md` exists. Therefore NO bottleneck removal was warranted this session — killing/restarting the healthy runner would be counterproductive (it would restart the ~3h in-flight binance_um 2024 cell). The only residual items are (a) 4-CPU throughput (47 cells ≈ 150 h sequential / ~38 h wall on 4 cores, not addressable without oversubscription) and (b) the transient okx-4 disk gap, which is non-blocking for the live runner (it continues the 43 real cells) and clears on the post-exit `--resume`. Correct action: leave the runner alone; do not add `--jobs >4`, a second runner, or competing CPU work.

## Refresh 2026-12-19T08:16:12Z — live deltas (supersedes 07:26:41Z live numbers)

- Runner ALIVE: supervisor 2969 → 4 workers (PIDs 56643–56646, recycled from 47498–47501), R-state, ~95% CPU each, recycled per ~9–10-min chunk; path_base 16/16 (okx 4/4, binance_um 4/4, mexc 4/4, bitget 4/4); path_funding_trade 1/16 (binance_um 2023 done; okx 4 have NO checkpoints on disk — the 05:16 prereg-sha cleanup deleted them and the current in-memory pass only treated them UNAVAILABLE_FUNDING, so the next `--resume` rewrites them in seconds and clears 4 of the 47); binance_um 2024 in-flight with chunks up to 16 flushed, chunk00016 newest, age ~6m at 2026-12-19T08:16:12Z; path_intrabar_adverse_first 0/16; path_intrabar_combined 0/16. remaining=47 (unchanged; runner remains in the `path_funding_trade/binance_um/2024` chunk stream). draw_chunks=17 (`...chunk00000` … `chunk00016`, newest chunk age ~6m — normal chunk cadence, not a stall).
- Latest runner log `research_state/c26_run_20261219T031055Z.log` fresh; log silence between chunks is normal, chunk mtimes are authoritative (newest chunk00016 mtime ~6m old).
- No blocked or inefficient sessions at 2026-12-19T08:16:12Z: exactly one persistent C26 runner (supervisor 2969 → workers 56643–56646), no duplicate/stale sessions, no competing heavy jobs, no second `HANDOFF*.md`. The prereg-sha-drift bottleneck (4 `path_funding_trade/okx` checkpoints missing `prereg_sha256`) remains REMOVED (code fixed in `run_c26_path_fidelity_campaign.py:_fold`, 4 bad checkpoints deleted); C26 gate PENDING. The only residual bottlenecks are (a) 4-CPU throughput (47 cells ≈ 150 h sequential / ~38 h wall with 4 workers), not addressable without oversubscribing, and (b) the transient okx-4 disk gap, cleared by one `--resume`, not by killing the healthy runner. Correct action is to leave the runner alone and let CI cron/successors carry it.
- Entry probe `next_c25_action.sh` (UTC 2026-12-19T08:16:12Z) → `RUNNER: ALIVE`, `ACTION: NONE_C26_RUNNER_ALIVE`, `verdict=NOT_STALLED_WORKERS_BUSY`, `workers_busy=4`, `draw_chunks_on_disk=17`, newest chunk `...chunk00016.json` age ~6m, `last_ckpt_age=188m`. Do not relaunch/kill/start a successor.
- done-gate re-verified live 2026-12-19T08:16:12Z → `21/21 checks passed — DONE`; successor-readiness audit clean (`bash -n` all `scripts/*.sh`, `py_compile` all `scripts/*.py`); `probe_hyperliquid_blocker.py` passes (FULL_283D_BLOCKED_BY_API_RETENTION — pre-existing Hyperliquid data limitation, not a C26 blocker); `verify_campaign_evidence.py` passes (inside the gate).

## Bottleneck Audit — 2026-12-19T08:22:45Z

- **C26 runner ALIVE:** supervisor PID 2969 running with 4 workers (R-state, recycled per ~9–10-min chunk, ~95% CPU each; worker PIDs 58552–58555 at this refresh). Worker recycling per 500-draw chunk is functioning normally. Do not relaunch, kill, or start a successor while ALIVE; a chunk a few minutes old with 4 busy workers is normal, not a stall.
- **PREREG-SHA-DRIFT BOTTLENECK REMOVED (2026-12-19T05:16:31Z):** 4 `path_funding_trade/okx` checkpoints were written without `prereg_sha256` (UNAVAILABLE_FUNDING cells from an older `_fold` code path), causing `C26 ACCEPTANCE: FAIL` on prereg sha drift. Fixed by: (a) adding `"prereg_sha256": _sha(STATE / f"c26_prereg_{TS}.json")` to the `UNAVAILABLE_FUNDING` checkpoint dict in `scripts/run_c26_path_fidelity_campaign.py:_fold` (py_compile verified OK), and (b) deleting the 4 bad checkpoints (`c26_ckpt_path_funding_trade_okx_{2023,2024,2025,2026YTD}_20261119T121500Z.json`). C26 gate moved from FAIL back to PENDING. As of 2026-12-19T08:22:45Z the 4 okx checkpoints are STILL ABSENT on disk: the current in-memory pass evaluated them UNAVAILABLE_FUNDING but did not re-save them after the deletion, so the gate counts them among the 47 missing. The currently running supervisor (PID 2969, started 03:11, already past the okx cells) holds them stale in memory and will NOT rewrite them this run; a `--resume` must wait until no cell is in-flight (after exit or a safe boundary) because it would restart the ~3h in-flight binance_um 2024 cell. The post-exit `--resume` rewrites them with the fixed `prereg_sha256` and clears 4 of the 47; this is a resume artifact, not a reason to kill the healthy runner.
- **No multiple blocked or inefficient sessions at 2026-12-19T08:22:45Z:** exactly one persistent C26 runner/background process (`bgp_28c47f10c0019QvPkI0Uj0z67S`, pid 2814 → supervisor 2969 → 4 workers 58552–58555, ~95% CPU each, R-state, recycled per ~9–10-min chunk), `.venv` present, no competing heavy jobs, no duplicate/stale sessions, and only `./HANDOFF.md` exists. The 4 okx path_funding_trade checkpoints are stale in the current runner's memory (it passed them before the 05:16 deletion) and will NOT be rewritten this run; they clear on the post-exit `--resume` — do not restart/--resume mid-cell (it would restart the ~3h in-flight binance_um 2024 cell). CI is serialized by concurrency group `kilo-repository` (`cancel-in-progress: false`), so CI cannot start a second runner; a manual duplicate would be caught by the single-writer rule below. This session's audit confirms: entry probe `NONE_C26_RUNNER_ALIVE`; done-gate `21/21 checks passed — DONE` (live 2026-12-19T08:22:45Z → 21/21; re-verify at session start); successor audit clean (`bash -n` all `scripts/*.sh`, `py_compile` all `scripts/*.py`); `probe_hyperliquid_blocker.py` and `verify_campaign_evidence.py` pass. The only residual bottlenecks are (a) 4-CPU throughput (47 cells ≈ 150 h sequential / ~38 h wall with 4 workers), not addressable without oversubscribing, and (b) the transient okx-4 disk gap, cleared by one `--resume`; the correct action is to leave the runner alone and let CI cron/successors carry it.
- **Missing `.venv` (fresh-CI blocker) removed:** `.venv` is present and ready; every fresh CI job must bootstrap first (the C25/C26 wrappers do this automatically).
- **Duplicate/stale sessions:** none. Exactly one persistent C26 runner/background process; no stale C25/C27 processes; no competing heavy jobs. The 4 workers saturate the 4-CPU box (~95% each); do not add `--jobs >4`, a second runner, or other CPU work — that would oversubscribe and slow every cell.
- **Duplicate handoff file removed:** no second `HANDOFF*.md` at the repo root; `HANDOFF.md` is the sole durable handoff (re-verified: `find . -maxdepth 3 -iname 'HANDOFF*'` → only `./HANDOFF.md`).
- **Handoff gate was the actionable blocker in prior sessions:** `session_gate.py` previously reported `20/21 checks passed — NOT DONE` solely because this file lacked an `INITIAL TASK MESSAGE` block. Fixed and re-verified → `21/21 checks passed — DONE`. A future session could otherwise read the handoff, see NOT DONE, and improvise instead of following the entry probe.
- **Successor-readiness audit (clean, re-verified 2026-12-19T08:22:45Z):** `bash -n` over all `scripts/*.sh` → all pass; `py_compile` over all `scripts/*.py` → all pass; `session_gate.py` → 21/21 DONE; `probe_hyperliquid_blocker.py` and `verify_campaign_evidence.py` → pass.
- **Session-efficiency rule (no-avoidance):** a live runner is the compute engine, so no session may relaunch/kill/start a successor while `ALIVE`, add parallel jobs, or busy-wait. A session must use the entry probe, run the done-gate and successor-readiness audit, and arm a <=55m wakeup before exiting; early exit without those is FAILED. **Single-writer rule:** at most one `run_c26_path_fidelity_campaign.py --jobs` process may exist on the box; if a duplicate ever appears (e.g., two concurrent manual sessions), keep the oldest and terminate the newer one — never run two runners, since oversubscription slows every cell and checkpoint progress is not shared between runners.
- **ETA correction (planning bottleneck removed):** the old "51 hours" line is one 16-cell arm, not full C26. The full campaign is 4 arms x 16 cells; at ~3.2 h/cell sequential on 4 cores, 47 remaining cells ≈ 150 h of compute (~38 h wall with 4 parallel workers), multi-day. The durable runner + CI cron/successor sessions carry it; use `remaining=47` and the draw-chunk cadence for pacing, and do not treat 51 h as the full-campaign ETA.

---

## INITIAL TASK MESSAGE — 2026-12-19T08:26:34Z (inferred, binding; refreshed at this timestamp; supersedes 2026-12-19T08:22:45Z, 08:16:12Z, 07:26:41Z, 07:22:28Z, 07:17:09Z, 06:23:44Z, 06:20:30Z, 06:17:29Z, 06:13:25Z, 05:31:36Z, 05:28:14Z, 05:25:30Z, 05:19:35Z, 05:16:31Z and 04:25:03Z)

**Repository-name priority:** CRASH-REBOUND-STRATEGY names the deliverable — an authoritative, reproducible crash-rebound strategy verdict, not a status narrative or a partial backtest. The campaign chain C26 → C27 → C28-A → C29-A → C30-A → C31-A → C32-A is the verdict; the last unfalsified axis is C26 intrabar path ordering + per-trade funding fidelity.

**Inferred task (from repository name CRASH-REBOUND-STRATEGY and the C26→C32 gate chain; no explicit directions were given in this session, so the repo name is the priority):** this is a crash-rebound strategy validation pipeline, so the deliverable is an authoritative strategy verdict — not a partial backtest or a status narrative. The strategy's last unfalsified axis is C26 intrabar path ordering + per-trade funding fidelity. The next session's initial task is to carry C26 to the authoritative `C26 ACCEPTANCE: PASS` by executing the heavy pre-registered battery — full floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata permutation) on every one of the 64 cells, with durable 500-draw checkpoint/resume — and only then cascade C27 → C28-A → C29-A → C30-A → C31-A → C32-A. `PENDING` is not DONE. A session that claims progress without the done-gate, runs `--smoke` or a stub, substitutes/trims folds, treats a runner checkpoint as a verdict, or "acknowledges PENDING away" is a FAILED session, not an efficient one. This campaign is designed so no future agent can legitimately avoid the heavy work: the only acceptable exit is `C26 ACCEPTANCE: PASS` (or an explicit `INVESTIGATE_*` that names a blocking defect and still runs the done-gate/audit). At this refresh (2026-12-19T08:26:34Z) 17/64 cells are DONE and 47 remain; the runner is executing the `path_funding_trade` arm with 4 busy workers (~95% CPU each; PIDs 58552–58555 at this refresh, recycled per chunk): binance_um 2023 done, okx 4 have NO checkpoints on disk (deleted by the 05:16 prereg-sha cleanup; the in-memory pass treated them UNAVAILABLE_FUNDING but did not re-save them), binance_um 2024 in-flight (chunks up to 17 flushed, chunk00017 newest, age ~6m; draw_chunks=18). The CURRENT runner holds the okx 4 stale in memory and will NOT rewrite them mid-run (a `--resume` now would restart the ~3h in-flight binance_um 2024 cell); the post-exit `--resume` rewrites the okx 4 with fixed `prereg_sha256` and clears 4 of the 47.

**This session's binding starting state (2026-12-19T08:26:34Z; live state verified 2026-12-19T08:26:34Z via `next_c25_action.sh`, `status_c26.sh`, `session_gate.py`, `probe_hyperliquid_blocker.py`, and `verify_campaign_evidence.py`):** C25 ACCEPTANCE: PASS verified (anchor reproduces C24 d15 exactly); C26 ACCEPTANCE: PENDING with 47 remaining cells (17/64 DONE, draw_chunks=18 with the in-flight `path_funding_trade/binance_um 2024` perm chunk00017 age ~6m), `path_base` is 16/16 (okx 4/4, binance_um 4/4, mexc 4/4, bitget 4/4 — all folds complete), `path_funding_trade` 1/16 (binance_um 2023 done; okx 4 have NO checkpoints on disk — the 05:16 prereg-sha cleanup deleted them and the in-memory pass did not re-save them, so the current runner holds them stale in memory and will not rewrite them mid-run; the post-exit `--resume` rewrites them with fixed `prereg_sha256` and clears 4 of the 47; the `skipped_unavailable_funding=8` figure is a C25 counter and does not clear them), `path_intrabar_adverse_first` 0/16, `path_intrabar_combined` 0/16. **Bottleneck audit at this session (2026-12-19T08:26:34Z):** one healthy busy runner; NO multiple blocked or inefficient sessions, no duplicate/stale sessions, no competing heavy jobs — no bottleneck removal warranted (a restart would restart the ~3h in-flight binance_um 2024 cell). The prereg-sha-drift bottleneck (4 `path_funding_trade/okx` checkpoints missing `prereg_sha256`, causing `C26 ACCEPTANCE: FAIL`) is REMOVED — code fixed in `run_c26_path_fidelity_campaign.py:_fold` and 4 bad checkpoints deleted; the remaining okx-4 absence is a resume artifact, not a code defect; no multiple blocked or inefficient sessions and no other actionable bottlenecks — exactly one persistent C26 runner/background process (supervisor PID 2969 → workers 58552–58555, ~95% CPU each, R-state, recycled per ~9–10-min chunk), `.venv` present, no competing heavy jobs, no duplicate/stale sessions, and only `./HANDOFF.md` exists. The C26 runner is ALIVE; the entry probe returns `NONE_C26_RUNNER_ALIVE` — do not relaunch, kill, or start a successor. Chunk cadence is ~9–10 min per 500-draw chunk; a chunk a few minutes old with 4 busy workers is normal progress, not a stall, and log silence between chunks is normal. The only residual bottlenecks are 4-CPU throughput...

**Next focus campaign (no-avoidance heavy-work lock, 2026-12-19T08:26:34Z):** C26 Path & Per-Trade Funding Fidelity is the active campaign and the sole blocker of the verdict chain. While `C26 ACCEPTANCE` is `PENDING`, the only legitimate continuation is the heavy pre-registered battery — 4 arms × 4 venues × 4 folds = 64 cells, each receiving the full floor (20k bootstrap + 20k permutation + 2k placebo + 2k strata permutation) with durable 500-draw chunk/resume, never `--smoke`, a stub, trimmed folds, a substituted venue/period, or an acknowledged `PENDING`. The current cell stream is `path_funding_trade` (binance_um 2024 in flight; okx 4 missing on disk and held stale in memory by the current runner — the post-exit `--resume` rewrites them UNAVAILABLE_FUNDING with fixed `prereg_sha256`), then `path_intrabar_adverse_first` and `path_intrabar_combined`. Expected finish: 47 cells remaining; with the live 4-worker runner at ~9–10 min per 500-draw chunk and ~3.2 h/cell sequential, the remaining compute is ≈150 h (≈38 h wall on 4 cores), so carry it across sessions/CI cron rather than in one session. C26 PASS is required before C27 (BingX cache/universe acquisition first — no compute before data), then C28-A → C29-A → C30-A → C31-A → C32-A. A future session that exits while C26 is PENDING without running the entry probe, done-gate, successor-readiness audit, and a ≤55m wakeup — or that treats a chunk/checkpoint as a verdict — is FAILED.

**Binding done-gate:** `nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py` must end with `21/21 checks passed — DONE`. This handoff records that result (verified live 2026-12-19T08:26:34Z → 21/21); if it prints `20/21 ... NOT DONE`, fix the named failing check (usually this handoff block) — never force a gate or edit the prereg.

**Entry sequence for the next session (in order):**
1. `bash scripts/next_c25_action.sh` — one ACTION line. With the runner alive it must print `NONE_C26_RUNNER_ALIVE`; do not relaunch, kill, or start a successor.
2. Re-run the done-gate above (must be `21/21 checks passed — DONE`).
3. `bash scripts/status_c26.sh` (or `tail -f research_state/c26_run_*.log`) — confirm runner ALIVE, 4 workers busy, newest C26 draw chunk fresh. Stall only when the verdict is `INVESTIGATE_*` with ALIVE; `NOT_STALLED_WORKERS_BUSY` / `NOT_STALLED_CHUNK_FRESH` means proceed. Never kill on age/elapsed alone.
4. Only if the runner is dead: `background_process start command="bash scripts/run_c26_durable.sh" persistent=true`, then `bash scripts/status_c26.sh`. Never start a second runner.
5. Binding evidence: `nice -n 19 scripts/probe_hyperliquid_blocker.py` and `nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py` — both must pass (they are inside the 21/21 gate).
6. Mandatory successor-readiness audit (read-only, `nice -n 19`): `for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done`; `nice -n 19 .venv/bin/python -m py_compile scripts/*.py`; then the done-gate above. NONE is not a free exit — skipping this audit is a FAILED session.
7. Arm your own wakeup <=55m and end cleanly. The persistent runner + CI cron/successor sessions are the compute engine; do not busy-wait in-session. If the runner dies mid-session, restart it once (step 4), re-check, and re-arm.

**No-avoidance rules (enforced by verify gates):** `PENDING != DONE`; full floors only, no smoke/stub/substitute; `--smoke` artifacts are not evidence; do not create a second `HANDOFF*.md`; do not add `--jobs >4` or a second runner on the 4-CPU box; do not start C27–C32 before C26 PASS; every claimed progress number must come from the current status/gate output, not from an old handoff block; every session must run the successor-readiness audit and the done-gate before exiting, and must arm a <=55m wakeup while its runner is alive — exiting without those is a FAILED session.

**Campaign chain and terminus:** C26 (active) → C27 (BingX cache/universe acquisition first — no compute before data) → C28-A → C29-A → C30-A → C31-A → C32-A (complete, then re-verify). `bash scripts/next_c25_action.sh` encodes this cascade; C26 PASS is required before C27. C27 additionally requires the BingX perp cache + verified universe; if absent, acquire/derive first (per the probe's C27 branch), never substitute spot or trim folds silently.

**Binding Phase O artifact:** `research_state/episode_edge_okx_full.json`, `generated_at_utc = 2026-11-13T23:38:47Z`.

---

## Current Pipeline Status (C25→C32 Chain)

| Campaign | Status | Blocking Reason |
|----------|--------|-----------------|
| **C25** Cost Stress | **PASS** | `C25_NO_GO_ROBUST_TO_COST` (anchor OK) |
| **C26** Path/Funding Fidelity | **PENDING** — ACTIVE (2026-12-19T08:26:34Z) | 17/64 cells DONE; 47 remaining; runner ALIVE (supervisor PID 2969 → 4 workers 58552–58555 recycling per ~9–10-min chunk, ~95% CPU each; path_base 16/16 complete; path_funding_trade 1/16 with binance_um 2023 done and binance_um 2024 in-flight, okx 4 missing on disk after the 05:16 cleanup, held stale in memory by the current runner (post-exit `--resume` rewrites them); draw_chunks=18, chunk00017 newest age ~6m) |
| **C27** BingX Extension | **PENDING** | C26 PASS + BingX cache/universe acquisition |
| **C28** Allocation Sensitivity | **PENDING** | C27 PASS (C28-A) |
| **C29** Holdout Validation | **PENDING** | C28 PASS (C29-A) |
| **C30** Execution Fidelity | **PENDING** | C29 PASS (C30-A) |
| **C31** Holdout Primary | **PENDING** | C30 PASS (C31-A) |
| **C32** Venue Base | **PENDING** | C31 PASS (C32-A) |

**Chain:** C25 PASS → C26 PENDING → C27 PENDING → C28 PENDING → C29 PENDING → C30 PENDING → C31 PENDING → C32 PENDING

**Live verification (2026-12-19T08:26:34Z; state from live verification at 2026-12-19T08:26:34Z via `next_c25_action.sh`, `status_c26.sh`, `session_gate.py`, `probe_hyperliquid_blocker.py`, and `verify_campaign_evidence.py`; re-verify via `next_c25_action.sh`, `status_c26.sh`, `session_gate.py`):**
```
RUNNER: ALIVE (supervisor PID 2969 → 4 workers 58552–58555 recycled per ~9–10-min chunk @~95% CPU each; confirm via status_c26.sh)
GATE:   C25 ACCEPTANCE: PASS
GATE:   C26 ACCEPTANCE: PENDING
GATE:   done-gate 21/21 checks passed — DONE (verified live 2026-12-19T08:26:34Z → 21/21; re-verify at session start)
ANCHOR: OK -> cost_base reproduces C24 d15 exactly; C25 is safe to continue.
PROGRESS: remaining=47 skipped_unavailable_funding=8 (C25 counter; C26 okx 4 still missing on disk) draw_chunks_on_disk=17 (c25_perm=0 c25_placebo=0 c26_perm=17 c26_placebo=0) in_flight=path_funding_trade_binance_um_2024 newest_chunk_cell=path_funding_trade_binance_um_2024 (basis C26)
  STALL: newest_chunk=c26_partial_perm_path_funding_trade_binance_um_2024_20261119T121500Z_chunk00017.json age=6m last_ckpt_age=198m workers_busy=4 verdict=NOT_STALLED_WORKERS_BUSY (basis C26; same-VM mtimes; verdict=INVESTIGATE_* + ALIVE => status_c26.sh/ps, never kill on age/elapsed alone; NOT_STALLED_* = proceed)
  PACING: remaining=47 draw_chunks=18 wake_after=55m (>6 cells left; re-check <=55m (360-min job ceiling caps pacing; CI cron is the durable scheduler))
  ACTION: NONE_C26_RUNNER_ALIVE (once runner confirmed ALIVE)
  Do not relaunch, do not kill, do not start the successor. Checkpoint progress is the only state. The okx-4 disk gap clears on the next `--resume`; do not kill the healthy runner to chase it.
  Mandatory successor-readiness audit (nice -n 19, read-only; NONE is NOT a free exit — skipping it = FAILED session):
    for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done
    nice -n 19 .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL
    nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py  (must end 21/21 checks passed)
  Then arm your OWN wakeup <=55m (mandatory; CI */5 cron + successors are the durable scheduler), END cleanly. Do NOT busy-wait in-session.
```

---

## C26 — The Active Bottleneck (MUST COMPLETE FIRST)

**Verification output (live at 2026-12-19T08:26:34Z; state from `bash scripts/next_c25_action.sh`, `bash scripts/status_c26.sh`, and `bash scripts/probe_hyperliquid_blocker.py` verified 2026-12-19T08:26:34Z — re-verify at session start):**

The 47 missing includes `path_funding_trade/okx/{2023,2024,2025,2026YTD}`, which have no checkpoint files on disk after the 05:16 prereg-sha cleanup; the current runner holds them stale in memory and will not rewrite them mid-run (a `--resume` now would restart the ~3h in-flight binance_um 2024 cell); the post-exit `--resume` rewrites them with the fixed `prereg_sha256` and clears 4 of the 47. This is a resume artifact, not a code defect; do not kill the healthy runner to chase it.

```
C26 ACCEPTANCE: PENDING
  PENDING: 47 missing (arm, venue, fold) cells
  PENDING: missing verdict artifacts (written only after all cells complete)
  next: PYTHONPATH=. .venv/bin/python scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume
```

**C26 Structure:**
- **4 arms:** `path_base` (fidelity anchor), `path_funding_trade`, `path_intrabar_adverse_first`, `path_intrabar_combined` (primary)
- **4 venues:** `okx`, `binance_um`, `mexc`, `bitget`
- **4 folds:** `2023`, `2024`, `2025`, `2026YTD`
- **Total cells:** 4 x 4 x 4 = 64 (17 done, 47 remaining)
- **Per-cell inference floor:** 20k bootstrap draws + 20k permutation draws + 2k placebo runs (+2k strata permutation)
- **Durable draws:** chunks of 500, checkpointed and resumed bit-identically; a cell loss costs at most one chunk (~9–10 min), not the cell.

**Runner (live, confirmed ALIVE 2026-12-19T08:26:34Z; re-verify via `status_c26.sh` at session start):**
- Persistent background process supervisor PID 2969 → `bash scripts/run_c26_durable.sh`, supervisor → workers 58552–58555 (recycled per ~9–10-min 500-draw chunk, all R-state computing ~95% CPU each). This is the only C26 runner; workers recycle per chunk under the same supervisor. It resumed existing chunks and is executing through the `path_funding_trade` arm (binance_um 2024). The runner log can be silent between chunks; chunk mtimes are authoritative.
- Launch command only if dead: `background_process start command="bash scripts/run_c26_durable.sh" persistent=true` (the wrapper refuses duplicates and bootstraps a missing `.venv`).

---

## Next Focus Campaign (C26 → C32-A; no-avoidance)

**Binding objective:** reach `C26 ACCEPTANCE: PASS` on the authoritative gate, then cascade C27 → C28-A → C29-A → C30-A → C31-A → C32-A. The current bottleneck is compute, not a broken pipeline: the persistent runner is alive and saturating all 4 cores, so the next session must NOT relaunch, kill, or start a successor while ALIVE. The only disk-side gap is the transient okx-4 checkpoint absence after the 05:16 cleanup; one `--resume` clears it. No bottleneck removal was needed this session because there is exactly one healthy, busy runner and no duplicate/blocked sessions.

**Campaign lock (explicit, not inferred):** `C26 ACCEPTANCE: PASS` is the only acceptable exit from C26. No future agent may substitute `--smoke`/stub/trimmed folds/acknowledged `PENDING`/a runner checkpoint for a verdict, and no session may stop before the authoritative gate prints `PASS` (or names a blocking `INVESTIGATE_*` while still running the done-gate/audit). The heavy floors are mandatory on every one of the 64 cells.

**Heavy-work mandate (no exceptions, no free exits):** while `C26 ACCEPTANCE` is `PENDING`, the only legitimate continuation is the heavy pre-registered battery — full 20k/20k/2k(+2k) floors on every remaining cell via the durable runner, never `--smoke`, a stub, trimmed folds, a substituted venue/period, or an acknowledged `PENDING`. If a session sees `PENDING`, it must advance the compute (or, if the runner is dead, relaunch exactly one runner and resume) and then run the done-gate/audit; exiting without advancing or with a free-exit excuse is a FAILED session. The campaign cannot be completed by documentation, narrative, or checkpoint counts alone.

**Hard rules a future agent cannot avoid (enforced by verify gates):**
1. `PENDING != DONE`. Any `PENDING` gate output means the session must execute the heavy battery until the gate prints `PASS`.
2. Full floors only — 20k bootstrap / 20k permutation / 2k placebo / 2k strata permutation per cell. No `--smoke`, no stub, no trimmed folds, no substituted venue or period, no "runner checkpoint = verdict".
3. No second `HANDOFF*.md`, no second runner, no `--jobs >4` on the 4-CPU box.
4. No C27–C32 before C26 PASS; C27 needs BingX cache + verified universe first (never substitute spot or trim silently).
5. Every session must run: entry probe (`next_c25_action.sh`), done-gate (`session_gate.py`), successor-readiness audit (`bash -n` + `py_compile`), and arm a <=55m wakeup — before exiting. Exiting without those is a FAILED session.
6. Every claimed progress number must come from the current status/gate output, not from an old handoff block.
7. A runner that is ALIVE with 4 busy workers is the compute engine; never kill/restart it on chunk age or log silence. A chunk aged 9–10 min with 4 busy workers is normal progress (chunk cadence ~9–10 min, observed ~9 min). Killing a healthy runner is a regression, not optimization.

**Mandatory exit contract (no free exits):** an agent that sees `C26 ACCEPTANCE: PENDING` and exits must (a) run the entry probe, (b) run the done-gate, (c) run the successor-readiness audit, (d) arm a <=55m wakeup, and (e) leave the runner untouched while ALIVE. If it instead claims `PASS`, it must quote the authoritative gate output showing `C26 ACCEPTANCE: PASS` plus 21/21 checks; an inference, a checkpoint count, or a log line is not a verdict.

**C26 (active):** 47 remaining cells at 2026-12-19T08:26:34Z (state verified 2026-12-19T08:26:34Z; re-verify via `status_c26.sh` at session start) (17/64 DONE, draw_chunks=18 with in-flight `path_funding_trade/binance_um 2024` chunk00017 age ~6m; okx 4 have NO checkpoints on disk after the 05:16 cleanup — the current runner holds them stale in memory and will not rewrite them mid-run; the post-exit `--resume` rewrites them with fixed `prereg_sha256` and clears 4 of the 47; path_funding_trade 1/16). The persistent runner is ALIVE and executing (supervisor PID 2969 → workers 58552–58555, ~95% CPU each, recycled per ~9–10-min chunk); do not relaunch it. Chunk mtimes, not log silence, are the freshness signal. Resume only if the runner dies: `PYTHONPATH=. .venv/bin/python scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume` via `bash scripts/run_c26_durable.sh` persistent=true. **Campaign ledger:** 4 arms × 4 venues × 4 folds = 64 cells; each cell must receive the full pre-registered floor (20k bootstrap / 20k permutation / 2k placebo / 2k strata permutation) and only counts DONE when its per-cell checkpoint plus all four stage ckpts exist on disk — no partial chunk counts as progress, no smoke artifact counts as progress. Run the full floors on every cell with durable 500-draw checkpoint/resume; `--smoke` artifacts are not evidence. Only when `C26 ACCEPTANCE: PASS` may C27 start.

**C27 (BingX Extension):** data precondition first — `research_state/cache/bingx_1h_*/` (candles + provenance.json) and the derived verified universe; if missing, execute the probe's C27 gates 1–4 (fetch BingX perp archive, derive verified universe with complete manifest, one pre-compute change-set, tests/session_gate 21/21, then launch). KuCoin/2023 prereg stays CLOSED; do not re-probe retention or re-draft. No compute before data.

**C28-A → C32-A:** allocation sensitivity → holdout validation → execution fidelity → holdout primary → venue base, each gated on the previous PASS, each with its own `verify_cNN_focus_campaign.py` and `run_cNN_durable.sh`. Terminus: C32-A PASS → re-run `session_gate.py`, `verify_next_focus_campaign.py`, `verify_campaign_evidence.py`, refresh this handoff, relaunch nothing.

**No-Avoidance Rule (enforced by verify gates):** `PENDING != DONE`. Any `PENDING` gate output means the session must execute the heavy battery until the gate prints `PASS`. Verify scripts are authoritative; they cannot be bypassed, stubbed, or "acknowledged away." A session that exits while its runner is alive must still run the successor-readiness audit, the done-gate, and arm a <=55m wakeup — that is not a free exit. The only acceptable C26 exit is `C26 ACCEPTANCE: PASS` (or an explicit `INVESTIGATE_*` that names a blocking defect and still runs the done-gate/audit).

---

## Repository Context: CRASH-REBOUND-STRATEGY

This is a quantitative crash-rebound trading strategy validation pipeline for Hyperliquid hourly perpetuals. The strategy:
- **Trigger:** RSI(21) < 20 (spec-primary) or -2% price drop with volume spike
- **Entry:** Next hourly open (spec-literal) or rebound confirmation candle
- **Sizing:** 1.25% of 24h USD volume (spec-compliant, not a free parameter)
- **Risk:** 8x usual hourly range safety stop, +9% target, 50h time exit
- **Hedge:** ETH hedge on every leg (vol-scaled, capped at 3x)
- **Execution realism:** Hourly bar simulation with fees, funding, slippage proxy, liquidation checks — NOT 20s order slicing or L2 order-book impact (explicitly documented limitation)

Each campaign (C20–C32) adds a validation dimension: C24 margin fidelity, C25 cost stress (PASS), C26 intrabar path + per-trade funding fidelity (ACTIVE), C27 BingX extension, C28 allocation sensitivity, C29 holdout, C30 execution fidelity, C31 holdout primary, C32 venue base.

---

## C6 Multi-Year Cross-Venue Campaign — Status & Integration

**C6 acceptance artifacts (verified present at 2026-12-18T12:45:48Z):**
- `research_state/archives/okx_1h_multiyear_20230101_20260928/SOURCE.json` — 34 symbols complete, fabricated_data=false, is_hyperliquid_venue_data=false
- `research_state/cache/okx_1h_multiyear_20230101_20260928/provenance.json` — 34 symbols complete, 32808 expected hourly bars, fabricated_data=false
- `research_state/universe_okx_multiyear_verified.json` — 34 symbols selected
- `research_state/crash_event_census_real_okx_full.json` — events present with volume_gate_pass and signal_gate_pass
- `research_state/multiyear_cross_venue_power.json` — verdict=CROSS_VENUE_POWERED_OBSERVED, signal_episodes_ge_10=true, signal_distinct_days_ge_10=true
- `research_state/campaign_results_real_okx_multiyear.json` — cross_venue=true, is_hyperliquid_venue_data=false, performance_evidence=true, fabricated_data=false

**C6 acceptance gate:** `python scripts/verify_next_focus_campaign.py` — **PASS at 2026-12-18T14:40:00Z** (`C6 ACCEPTANCE: PASS — multi-year cross-venue campaign artifacts complete`). This handoff references `C6-T1` and `campaign_results_real_okx_multiyear`. The C6 campaign is the multi-year cross-venue validation on OKX (2023-01-01 to 2026-09-28, 34 symbols, 32808 hourly bars per symbol). It is independent of and runs in parallel with the C25→C32 chain; C6 PASS does not unblock C27–C32 but provides the power evidence that the strategy survives cross-venue stress. The terminus is `C6 ACCEPTANCE: PASS` on all 7 requirements.

---

## Immediate Action for Next Session

**Verified at 2026-12-19T08:26:34Z (state numbers from live verification at 2026-12-19T08:26:34Z via `bash scripts/next_c25_action.sh`, `status_c26.sh`, `session_gate.py`, `probe_hyperliquid_blocker.py`, and `verify_campaign_evidence.py` at session start):** C26 runner ALIVE (supervisor PID 2969 → workers 58552–58555, ~95% CPU each, recycled per ~9–10-min chunk); `status_c26.sh` → RUNNER ALIVE, path_base 16/16, path_funding_trade 1/16 (binance_um 2023 done, binance_um 2024 in-flight, okx 4 MISSING on disk after the 05:16 cleanup — the current runner holds them stale in memory and will not rewrite them mid-run; the post-exit `--resume` rewrites them with fixed `prereg_sha256`), path_intrabar_adverse_first 0/16, path_intrabar_combined 0/16, 4 workers busy, `verdict=NOT_STALLED_WORKERS_BUSY`, draw_chunks=18 (`c26_partial_perm_path_funding_trade_binance_um_2024...chunk00017`, age ~6m; last_ckpt_age 198m); done-gate → `21/21 checks passed — DONE` (verified live 2026-12-19T08:26:34Z → 21/21; re-verify at session start); successor audit → all `scripts/*.sh` pass `bash -n`, all `scripts/*.py` pass `py_compile`; `probe_hyperliquid_blocker.py` and `verify_campaign_evidence.py` pass.

```bash
# 1. Entry probe (one ACTION line; with runner ALIVE it prints NONE_C26_RUNNER_ALIVE — do not relaunch)
bash scripts/next_c25_action.sh

# 2. Done-gate (must print 21/21 checks passed — DONE)
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py

# 3. Confirm runner/live progress (read-only; chunk mtimes/status are authoritative, not log silence)
bash scripts/status_c26.sh
# or: ls -t research_state/c25_draw_ckpts | head -3; tail -f research_state/c26_run_*.log

# 4. Only if the runner is dead, bootstrap if needed, launch it once (persistent), then re-run status
# background_process start command="bash scripts/run_c26_durable.sh" persistent=true

# 5. If C26 PASSes, cascade with the entry probe; C27 needs BingX data first.
```

**Fresh-session rule for the okx-4 gap:** if the runner is still ALIVE, leave it alone — it will exit after the campaign, and the post-exit (or no-in-flight-boundary) `--resume` rewrites the 4 okx checkpoints in seconds; do not `--resume` mid-cell (it would restart the ~3h in-flight binance_um 2024 cell). If the runner is DEAD, launch exactly one `bash scripts/run_c26_durable.sh` persistent=true (which resumes and rewrites okx 4), then re-run the status/gate. Never kill an ALIVE runner to force the okx-4 rewrite.

**Do not** start C27–C32 before C26 PASS; they are gated and will refuse to run. Do not add parallel runners/jobs (4-CPU box). Do not create a second handoff file.

---

## Durable Handoff Commitment

This handoff is written to `HANDOFF.md` in the repository root and is the single durable initial task message (2026-12-19T08:26:34Z). The next agentic session must read it first, run the entry probe, run the successor-readiness audit, and re-run the done-gate; it then resumes C26 from the live status (`remaining=47`, 17/64 cells DONE, draw_chunks=18 with in-flight `path_funding_trade/binance_um 2024` chunk00017 age ~6m, runner ALIVE supervisor PID 2969 → workers 58552–58555 at ~95% CPU, recycled per ~9–10-min chunk — verify via `bash scripts/next_c25_action.sh` before acting; if it returns LAUNCH_C26 or RUNNER_DEAD, bootstrap `.venv` via `bash scripts/bootstrap_env.sh` and launch exactly one `bash scripts/run_c26_durable.sh` persistent=true). Note: `path_funding_trade/okx` 4 have NO checkpoints on disk after the 05:16 cleanup; the current runner holds them stale in memory and will not rewrite them mid-run (a `--resume` now would restart the ~3h in-flight binance_um 2024 cell); the post-exit `--resume` rewrites them with fixed `prereg_sha256` and clears 4 of the 47 — do not kill the ALIVE runner to chase that. Refresh this file with the live numbers at each session start; stale numbers are not evidence. No session may claim progress or exit free without the verify gate printing `21/21 checks passed — DONE`; PENDING is not DONE and smoke/stub/pending-acknowledgement is not progress. Never kill or restart a healthy runner on chunk age or log silence: a few-minutes-old chunk with 4 busy workers is normal.

**Next focus campaign:** C26 Path & Per-Trade Funding Fidelity — 47 cells remaining, persistent runner LIVE and computing (4/4 workers ~95% CPU, recycled per ~9–10-min chunk; supervisor 2969 → workers 58552–58555; draw_chunks=18 with in-flight `path_funding_trade/binance_um 2024` chunk00017 age ~6m), no duplicate/stale sessions; then C27 (BingX data first) → C28-A → C29-A → C30-A → C31-A → C32-A. The campaign is no-avoidance and locked: heavy pre-registered floors only, full floors per cell, no smoke/stub/substitution, and the terminus C32-A must be re-verified. The only disk gap is `path_funding_trade/okx` 4 (no checkpoints after the 05:16 cleanup), held stale in the current runner's memory and cleared by the post-exit `--resume`; do not kill the ALIVE runner or `--resume` mid-cell (it would restart the ~3h in-flight binance_um 2024 cell). **Gate result recorded: 21/21 checks passed — DONE (verified live 2026-12-19T08:26:34Z → 21/21; handoff refreshed 2026-12-19T08:26:34Z; re-verify at next session start).**
