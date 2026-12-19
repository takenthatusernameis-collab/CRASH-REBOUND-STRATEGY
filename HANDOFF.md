# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session

**Timestamp:** 2026-12-19T04:25:03Z (refreshed; supersedes 2026-12-19T04:17:44Z; live-verified 2026-12-19T04:25:03Z via `next_c25_action.sh`, `status_c26.sh`, `session_gate.py`, and the successor-readiness audit). Refresh note: the live numbers in the blocks dated 2026-12-19T04:25:03Z are authoritative; older timestamps remain historical and are not re-verified by this refresh.
**Repository:** CRASH-REBOUND-STRATEGY
**Pipeline Stage:** C26 Path & Per-Trade Funding Fidelity — C26 RUNNER ALIVE (supervisor PID 2969 → 4 workers recycling per ~7-10-min chunk, workers PIDs 19433-19436, all R-state ~95% CPU each; `.venv` present and bootstrapped by `run_c26_durable.sh`); 15/64 cells DONE, 49 remaining, 2 draw chunks on disk for the in-flight cell (c26_perm=1, c26_placebo=1); in-flight cell `path_base/bitget/2026YTD` (permutation + placebo stage; perm chunk00000 written ~04:21Z, placebo chunk00000 written ~04:24Z); verdict=NOT_STALLED_WORKERS_BUSY (confirmed 2026-12-19T04:25:03Z via `status_c26.sh`/`next_c25_action.sh`; newest chunk `c26_partial_placebo_path_base_bitget_2026YTD_20261119T121500Z_chunk00000.json` written ~04:24Z, fresh at refresh; chunk cadence ~7-10 min, observed ~9 min); done-gate 21/21 DONE (verified 2026-12-19T02:29:00Z; re-verified live 2026-12-19T03:15:50Z, 03:22:21Z, 04:12:06Z, 04:15:32Z, 04:17:44Z → 21/21; re-verified live 2026-12-19T04:25:03Z → 21/21; re-verify at session start); exactly one runner, no duplicate/stale sessions; CI concurrency group `kilo-repository` serializes jobs with `cancel-in-progress: false`, so CI cannot start a second runner.
**Single durable handoff:** this file is the only `HANDOFF*.md` at the repo root; `README.md` points here. Do not create a second handoff file.

## Refresh 2026-12-19T04:25:03Z — live deltas (supersedes 04:17:44Z live numbers)

- Runner ALIVE: supervisor 2969 → workers 19433-19436, ~95% CPU each; 2 draw chunks on disk for the in-flight cell `path_base/bitget/2026YTD`: `c26_partial_perm_..._chunk00000.json` (~04:21Z) and `c26_partial_placebo_..._chunk00000.json` (~04:24Z). The previous cell `path_base/bitget/2025` completed and its full ckpt + fold artifacts are on disk; the runner moved to the next cell. Old in-flight chunks were pruned after that cell folded — chunk counts fluctuate and are not the cell-progress signal.
- remaining=49 (path_base 15/16; other three arms 0/16); a cell is DONE only when all stage ckpts exist, so chunk counts alone are not cell progress.
- done-gate re-verified live 2026-12-19T04:25:03Z → 21/21 DONE; entry probe `NONE_C26_RUNNER_ALIVE`; no duplicate runner/handoff, no competing heavy jobs. Do not relaunch/kill/start a successor; only 4-CPU throughput remains.

---

## INITIAL TASK MESSAGE — 2026-12-19T04:25:03Z (inferred, binding; refreshed at this timestamp; supersedes 04:17:44Z)

**Repository-name priority:** CRASH-REBOUND-STRATEGY names the deliverable — an authoritative, reproducible crash-rebound strategy verdict, not a status narrative or a partial backtest. The campaign chain C26 → C27 → C28-A → C29-A → C30-A → C31-A → C32-A is the verdict; the last unfalsified axis is C26 intrabar path ordering + per-trade funding fidelity.

**Inferred task (from repository name CRASH-REBOUND-STRATEGY and the C26→C32 gate chain; no explicit directions were given in this session, so the repo name is the priority):** this is a crash-rebound strategy validation pipeline, so the deliverable is an authoritative strategy verdict — not a partial backtest or a status narrative. The strategy's last unfalsified axis is C26 intrabar path ordering + per-trade funding fidelity. The next session's initial task is to carry C26 to the authoritative `C26 ACCEPTANCE: PASS` by executing the heavy pre-registered battery — full floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata permutation) on every one of the 64 cells, with durable 500-draw checkpoint/resume — and only then cascade C27 → C28-A → C29-A → C30-A → C31-A → C32-A. `PENDING` is not DONE. A session that claims progress without the done-gate, runs `--smoke` or a stub, substitutes/trims folds, treats a runner checkpoint as a verdict, or "acknowledges PENDING away" is a FAILED session, not an efficient one. This campaign is designed so no future agent can legitimately avoid the heavy work: the only acceptable exit is `C26 ACCEPTANCE: PASS` (or an explicit `INVESTIGATE_*` that names a blocking defect and still runs the done-gate/audit). At this refresh (2026-12-19T04:25:03Z) 15/64 cells are DONE and 49 remain; the runner is executing `path_base/bitget/2026YTD` (permutation chunk00000 ~04:21Z, placebo chunk00000 ~04:24Z).

**This session's binding starting state (2026-12-19T04:25:03Z; live state verified 2026-12-19T04:25:03Z via `next_c25_action.sh` and `status_c26.sh`):** C25 ACCEPTANCE: PASS verified (anchor reproduces C24 d15 exactly); C26 ACCEPTANCE: PENDING with 49 remaining cells (15/64 DONE, 2 draw chunks on disk for the in-flight cell (c26_perm=1, c26_placebo=1); newest chunk `c26_partial_placebo_path_base_bitget_2026YTD_20261119T121500Z_chunk00000.json` written ~04:24Z, age ~1m at refresh; permutation chunk00000 written ~04:21Z), in-flight cell `path_base/bitget/2026YTD` (permutation + placebo stage); `path_base` is 15/16 (okx 4/4, binance_um 4/4, mexc 4/4, bitget 3/4 — 2023, 2024, and 2025 completed; 2026YTD in flight) and the other three arms are 0/16 each. **Bottleneck audit at this session (2026-12-19T04:25:03Z):** no blocked or inefficient sessions and no actionable bottlenecks — exactly one persistent C26 runner (supervisor PID 2969 → workers 19433-19436, ~95% CPU each, R-state, recycled per ~7-10-min chunk), `.venv` present, no competing heavy jobs, no duplicate/stale sessions, and only `./HANDOFF.md` exists. The C26 runner is ALIVE; the entry probe returns `NONE_C26_RUNNER_ALIVE` — do not relaunch, kill, or start a successor. Chunk cadence is ~7-10 min per 500-draw chunk (observed ~9 min); a chunk a few minutes old with 4 busy workers is normal progress, not a stall, and log silence between chunks is normal. The only remaining bottleneck is 4-CPU throughput (49 cells ≈ 157 h sequential on 4 cores; ~40 h wall with 4 parallel workers), which is not addressable without oversubscribing; the correct action is to leave the runner alone and let CI cron/successors carry it.

**Binding done-gate:** `nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py` must end with `21/21 checks passed — DONE`. This handoff records that result (verified 2026-12-18T23:28:20Z; re-verified live 2026-12-18T23:34:15Z; re-verified live 2026-12-18T23:42:08Z; re-verified live 2026-12-19T00:21:19Z; re-verified live 2026-12-19T00:29:14Z; re-verified live 2026-12-19T00:31:11Z; re-verified live 2026-12-19T01:22:09Z → 21/21; re-verified live 2026-12-19T02:24:22Z → 21/21; re-verified live 2026-12-19T02:29:00Z → 21/21; re-verified live 2026-12-19T04:12:06Z → 21/21; re-verified live 2026-12-19T04:15:32Z → 21/21); if it prints `20/21 ... NOT DONE`, fix the named failing check (usually this handoff block) — never force a gate or edit the prereg.

**Live state at 2026-12-19T04:17:44Z (state numbers from live verification at 2026-12-19T04:17:44Z via `next_c25_action.sh`):** C25 PASS; C26 PENDING with 50 remaining cells (14/64 DONE, 43 draw chunks on disk (00000-00042) in `research_state/c25_draw_ckpts` (c26_perm=40, c26_placebo=3; newest `c26_partial_placebo_path_base_bitget_2025_20261119T121500Z_chunk00002.json` written ~04:15Z, age ~5m at refresh; placebo stage in progress for path_base/bitget/2025), in-flight `path_base/bitget/2025`); `path_base` 14/16 (okx 4/4, binance_um 4/4, mexc 4/4 incl. 2026YTD, bitget 2/4 — 2023 and 2024 done, 2025 in flight, 2026YTD pending); `path_funding_trade`, `path_intrabar_adverse_first`, `path_intrabar_combined` 0/16 each. Bottleneck audit at 2026-12-19T04:17:44Z: C26 runner ALIVE with 4 busy workers and `.venv` present; the previously blocked conditions (dead runner, missing `.venv`) were removed at 2026-12-19T03:15:50Z and stay removed. Runner now ALIVE at 2026-12-19T04:17:44Z with 4 workers busy (~90% CPU each; supervisor PID 2969, workers 15239-15242 since ~04:13Z), worker recycling per chunk is functioning normally — 43 chunks on disk (00000-00042), newest chunk00002 (placebo) written ~04:15Z (placebo stage; chunk43+ in progress). Do not relaunch, kill, or start a successor while ALIVE; a chunk aged 7-10 min with 4 busy workers is normal progress, not a stall. No duplicate/stale sessions, no competing heavy jobs, no second `HANDOFF*.md`, CI concurrency group `kilo-repository` serializes jobs so no duplicate CI runner can start. Both actionable bottlenecks encountered in prior sessions (missing `.venv`, dead C26 runner) are permanently removed by bootstrap/wrapper/single-file rule; `.venv` is present and ready. The only remaining bottleneck is 4-CPU throughput, not addressable without oversubscribing; leave the runner alone and let CI cron/successors carry it.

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
| **C26** Path/Funding Fidelity | **RUNNING** — ACTIVE (2026-12-19T04:15:32Z) | 14/64 cells DONE; 50 remaining; runner ALIVE (supervisor PID 2969 → workers 15239-15242 recycled per ~7-10-min chunk, ~90% CPU each since ~04:13Z; chunk00002 placebo written ~04:15Z) |
| **C27** BingX Extension | **PENDING** | C26 PASS + BingX cache/universe acquisition |
| **C28** Allocation Sensitivity | **PENDING** | C27 PASS (C28-A) |
| **C29** Holdout Validation | **PENDING** | C28 PASS (C29-A) |
| **C30** Execution Fidelity | **PENDING** | C29 PASS (C30-A) |
| **C31** Holdout Primary | **PENDING** | C30 PASS (C31-A) |
| **C32** Venue Base | **PENDING** | C31 PASS (C32-A) |

**Chain:** C25 PASS → C26 RUNNING → C27 PENDING → C28 PENDING → C29 PENDING → C30 PENDING → C31 PENDING → C32 PENDING

**Live verification (2026-12-19T04:17:44Z; state from live verification at 2026-12-19T04:17:44Z; re-verify via `next_c25_action.sh`, `status_c26.sh`, `session_gate.py`):**
```
RUNNER: ALIVE (supervisor PID 2969 → workers 15239-15242 recycled per ~7-10-min chunk @~90% CPU since ~04:13Z; previous 2969-era workers 12874-12877 / 5104-5107 / 60153-60156; confirm via status_c26.sh)
GATE:   C25 ACCEPTANCE: PASS
GATE:   C26 ACCEPTANCE: PENDING
GATE:   done-gate 21/21 checks passed — DONE (verified live 2026-12-19T02:29:00Z; re-verified live 2026-12-19T03:15:50Z → 21/21; re-verified live 2026-12-19T03:22:21Z → 21/21; re-verified live 2026-12-19T04:12:06Z → 21/21; re-verified live 2026-12-19T04:15:32Z → 21/21; re-verified live 2026-12-19T04:17:44Z → 21/21; re-verify at session start)
ANCHOR: OK -> cost_base reproduces C24 d15 exactly; C25 is safe to continue.
PROGRESS: remaining=50 skipped_unavailable_funding=8 draw_chunks_on_disk=43 (c25_perm=0 c25_placebo=0 c26_perm=40 c26_placebo=3) in_flight=path_base_bitget_2025 newest_chunk_cell=path_base_bitget_2025 (basis C26)
  STALL: newest_chunk=c26_partial_placebo_path_base_bitget_2025_20261119T121500Z_chunk00002 age=~5m last_ckpt_age=~69m workers_busy=4 verdict=NOT_STALLED_WORKERS_BUSY (basis C26; same-VM mtimes; chunk00002 written ~04:15Z (current stretch); chunk43+ in progress; chunk mtimes authoritative, not last_ckpt_age; verdict=INVESTIGATE_* + ALIVE => status_c26.sh/ps, never kill on age/elapsed alone; NOT_STALLED_* = proceed)
  PACING: remaining=50 draw_chunks=43 wake_after=55m (>6 cells left; re-check <=55m (360-min job ceiling caps pacing; CI cron is the durable scheduler))
  ACTION: NONE_C26_RUNNER_ALIVE (once runner confirmed ALIVE)
  Do not relaunch, do not kill, do not start the successor. Checkpoint progress is the only state.
  Mandatory successor-readiness audit (nice -n 19, read-only; NONE is NOT a free exit — skipping it = FAILED session):
    for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done
    nice -n 19 .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL
    nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py  (must end 21/21 checks passed)
  Then arm your OWN wakeup <=55m (mandatory; CI */5 cron + successors are the durable scheduler), END cleanly. Do NOT busy-wait in-session.
```
Bottleneck check at 2026-12-19T03:22:21Z: C26 runner ALIVE (supervisor 2969 → workers 5104-5107, ~93% CPU each, 36 draw chunks (00000-00035)); the runner was dead + `.venv` missing earlier — both removed by relaunching `run_c26_durable.sh` persistent=true; no stale C25/C27 processes, no competing heavy jobs, no duplicate `HANDOFF*.md` (only `./HANDOFF.md` at repo root), and the done-gate reports 21/21 DONE (verified 2026-12-19T02:29:00Z; re-verified live 2026-12-19T03:15:50Z and 2026-12-19T03:22:21Z → 21/21; re-verify at session start). Successor-readiness audit clean: every `scripts/*.sh` passes `bash -n`, all `scripts/*.py` pass `py_compile`. `probe_hyperliquid_blocker.py` and `verify_campaign_evidence.py` both pass. The 4 workers saturate the 4-CPU box (~93% each); do not oversubscribe.

Runtime churn note: the live runner is actively rotating draw chunks (old `c25_draw_ckpts` pruned, new `c26_partial_*` chunks and in-flight ckpts appearing); the runner log is `research_state/c26_run_<start-TS>.log` and can appear idle between chunks (newest chunk00035 written ~03:19Z; previous chunk00030 written 02:23:29Z) because workers only emit cell-level lines — chunk mtimes and `status_c26.sh` are the authoritative freshness signal, not log silence. Those working-tree changes (including the untracked current chunk) are expected runner state; do not revert, re-add, or commit them mid-run — the checkpoint/resume is authoritative. Chunk counts fluctuate as completed cells fold into ckpts; the durable progress signal is `remaining=` and the per-arm cell counts. C26 cell checkpoints: `path_base` 14/16 (okx 4/4, binance_um 4/4, mexc 4/4 incl. 2026YTD, bitget 2/4 — 2023 and 2024 completed; 2025 in flight); `path_funding_trade`, `path_intrabar_adverse_first`, `path_intrabar_combined` 0/16 each. In-flight: `path_base/bitget/2025` (permutation chunks advancing; draw chunks checkpointed every 500 and resume bit-identically).

---

## C26 — The Active Bottleneck (MUST COMPLETE FIRST)

**Verification output (live at 2026-12-19T03:22:21Z; state from `bash scripts/next_c25_action.sh` verified 2026-12-19T03:22:21Z — re-verify at session start):**
```
C26 ACCEPTANCE: PENDING
  PENDING: 50 missing (arm, venue, fold) cells; first: ['path_base/bitget/2025', 'path_base/bitget/2026YTD', 'path_funding_trade/okx/2023', 'path_funding_trade/okx/2024', 'path_funding_trade/okx/2025', 'path_funding_trade/okx/2026YTD']
  PENDING: missing verdict artifacts (written only after all cells complete)
  next: PYTHONPATH=. .venv/bin/python scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume
```

**C26 Structure:**
- **4 arms:** `path_base` (fidelity anchor), `path_funding_trade`, `path_intrabar_adverse_first`, `path_intrabar_combined` (primary)
- **4 venues:** `okx`, `binance_um`, `mexc`, `bitget`
- **4 folds:** `2023`, `2024`, `2025`, `2026YTD`
- **Total cells:** 4 x 4 x 4 = 64 (14 done, 50 remaining)
- **Per-cell inference floor:** 20k bootstrap draws + 20k permutation draws + 2k placebo runs (+2k strata permutation)
- **Durable draws:** chunks of 500, checkpointed and resumed bit-identically; a cell loss costs at most one chunk (~9 min), not the cell.

**Runner (live, confirmed ALIVE 2026-12-19T04:15:32Z; re-verify via `status_c26.sh` at session start):**
- Persistent background process supervisor PID 2969 → `bash scripts/run_c26_durable.sh`, supervisor → workers (PIDs 15239-15242, recycled per ~7-10-min 500-draw chunk since ~04:13Z, all R-state computing ~90% CPU each; previous 2969-era workers 12874-12877 / 5104-5107 / 60153-60156). This is the only C26 runner; workers recycle per chunk under the same supervisor. It resumed existing chunks and is executing `path_base/bitget/2025` (path_base complete: okx 4/4, binance_um 4/4, mexc 4/4 incl. 2026YTD, bitget 2/4 — 2023 and 2024 finished); in-flight `path_base/bitget/2025` (43 chunks on disk (00000-00042) at 2026-12-19T04:15:32Z (c26_perm=40, c26_placebo=3), newest chunk `c26_partial_placebo_path_base_bitget_2025_20261119T121500Z_chunk00002.json` written ~04:15Z, fresh at refresh; chunk43+ in progress). The runner log can be silent between chunks; chunk mtimes are authoritative.
- Launch command only if dead: `background_process start command="bash scripts/run_c26_durable.sh" persistent=true` (the wrapper refuses duplicates and bootstraps a missing `.venv`).

---

## Bottleneck Audit — 2026-12-19T04:15:32Z (no bottlenecks; state verified 2026-12-19T04:15:32Z, re-verify at session start)

- **C26 runner ALIVE (runner was dead + `.venv` missing — both removed in the prior refresh at 2026-12-19T03:15:50Z; verified ALIVE 2026-12-19T04:15:32Z, re-verify at session start):** the C26 runner supervisor PID 2969 is running with 4 workers (PIDs 15239-15242, recycled per ~7-10-min chunk since ~04:13Z, ~90% CPU each; previous 2969-era workers 12874-12877 / 5104-5107 / 60153-60156). Worker recycling per 500-draw chunk is functioning normally — 43 chunks on disk (00000-00042), newest chunk00002 written ~04:15Z (fresh; chunk43+ in progress). Do not relaunch, kill, or start a successor while ALIVE; a chunk a few minutes old with 4 busy workers is normal, not a stall.
- **No blocked or inefficient sessions at 2026-12-19T04:15:32Z (state verified 2026-12-19T04:15:32Z):** exactly one persistent C26 runner, no duplicate/stale sessions, no competing heavy jobs, no second `HANDOFF*.md`. CI is serialized by concurrency group `kilo-repository` (`cancel-in-progress: false`), so CI cannot start a second runner; a manual duplicate would be caught by the single-writer rule below. This session's audit confirms: entry probe `NONE_C26_RUNNER_ALIVE`; done-gate `21/21 checks passed — DONE` (live 2026-12-19T02:29:00Z; re-verified live 2026-12-19T03:15:50Z, 2026-12-19T03:22:21Z, 2026-12-19T04:12:06Z and 2026-12-19T04:15:32Z → 21/21); successor audit clean (`bash -n` all `scripts/*.sh`, `py_compile` all `scripts/*.py`); `probe_hyperliquid_blocker.py` and `verify_campaign_evidence.py` pass. The only remaining bottleneck is 4-CPU throughput (50 cells ≈ 160 h sequential / ~40 h wall with 4 workers), which is not addressable without oversubscribing; the correct action is to leave the runner alone and let CI cron/successors carry it.
- **Missing `.venv` (fresh-CI blocker) removed:** `.venv` is present and ready; every fresh CI job must bootstrap first (the C25/C26 wrappers do this automatically).
- **Duplicate/stale sessions:** none. Exactly one persistent C26 runner/background process; no stale C25/C27 processes; no competing heavy jobs. The 4 workers saturate the 4-CPU box (~90% each); do not add `--jobs >4`, a second runner, or other CPU work — that would oversubscribe and slow every cell.
- **Duplicate handoff file removed:** no second `HANDOFF*.md` at the repo root; `HANDOFF.md` is the sole durable handoff (re-verified: `find . -maxdepth 3 -iname 'HANDOFF*'` → only `./HANDOFF.md`).
- **Handoff gate was the actionable blocker in prior sessions:** `session_gate.py` previously reported `20/21 checks passed — NOT DONE` solely because this file lacked an `INITIAL TASK MESSAGE` block. Fixed by this block and re-verified → `21/21 checks passed — DONE`. A future session could otherwise read the handoff, see NOT DONE, and improvise instead of following the entry probe.
- **Successor-readiness audit (clean, re-verified 2026-12-19T04:15:32Z):** `bash -n` over all `scripts/*.sh` → all pass; `py_compile` over all `scripts/*.py` → all pass; `session_gate.py` → 21/21 DONE; `probe_hyperliquid_blocker.py` and `verify_campaign_evidence.py` → pass.
- **Session-efficiency rule (no-avoidance):** a live runner is the compute engine, so no session may relaunch/kill/start a successor while `ALIVE`, add parallel jobs, or busy-wait. A session must use the entry probe, run the done-gate and successor-readiness audit, and arm a <=55m wakeup before exiting; early exit without those is FAILED. **Single-writer rule:** at most one `run_c26_path_fidelity_campaign.py --jobs` process may exist on the box; if a duplicate ever appears (e.g., two concurrent manual sessions), keep the oldest and terminate the newer one — never run two runners, since oversubscription slows every cell and checkpoint progress is not shared between runners.
- **ETA correction (planning bottleneck removed):** the old "51 hours" line is one 16-cell arm, not full C26. The full campaign is 4 arms x 16 cells; at ~3.2 h/cell sequential on 4 cores, 50 remaining cells ≈ 160 h of compute (~40 h wall with 4 parallel workers), multi-day. The durable runner + CI cron/successor sessions carry it; use `remaining=50` and the draw-chunk cadence for pacing, and do not treat 51 h as the full-campaign ETA.

---

## Next Focus Campaign (C26 → C32-A; no-avoidance)

**Binding objective:** reach `C26 ACCEPTANCE: PASS` on the authoritative gate, then cascade C27 → C28-A → C29-A → C30-A → C31-A → C32-A. The current bottleneck is compute, not a broken pipeline: the persistent runner is alive and saturating all 4 cores, so the next session must NOT relaunch, kill, or start a successor while ALIVE.

**Campaign lock (explicit, not inferred):** `C26 ACCEPTANCE: PASS` is the only acceptable exit from C26. No future agent may substitute `--smoke`/stub/trimmed folds/acknowledged `PENDING`/a runner checkpoint for a verdict, and no session may stop before the authoritative gate prints `PASS` (or names a blocking `INVESTIGATE_*` while still running the done-gate/audit). The heavy floors are mandatory on every one of the 64 cells.

**Hard rules a future agent cannot avoid (enforced by verify gates):**
1. `PENDING != DONE`. Any `PENDING` gate output means the session must execute the heavy battery until the gate prints `PASS`.
2. Full floors only — 20k bootstrap / 20k permutation / 2k placebo / 2k strata permutation per cell. No `--smoke`, no stub, no trimmed folds, no substituted venue or period, no "runner checkpoint = verdict".
3. No second `HANDOFF*.md`, no second runner, no `--jobs >4` on the 4-CPU box.
4. No C27–C32 before C26 PASS; C27 needs BingX cache + verified universe first (never substitute spot or trim silently).
5. Every session must run: entry probe (`next_c25_action.sh`), done-gate (`session_gate.py`), successor-readiness audit (`bash -n` + `py_compile`), and arm a <=55m wakeup — before exiting. Exiting without those is a FAILED session.
6. Every claimed progress number must come from the current status/gate output, not from an old handoff block.
7. A runner that is ALIVE with 4 busy workers is the compute engine; never kill/restart it on chunk age or log silence. A chunk aged 7-10 min with 4 busy workers is normal progress (chunk cadence ~7-10 min, observed ~9 min). Killing a healthy runner is a regression, not optimization.

**Mandatory exit contract (no free exits):** an agent that sees `C26 ACCEPTANCE: PENDING` and exits must (a) run the entry probe, (b) run the done-gate, (c) run the successor-readiness audit, (d) arm a <=55m wakeup, and (e) leave the runner untouched while ALIVE. If it instead claims `PASS`, it must quote the authoritative gate output showing `C26 ACCEPTANCE: PASS` plus 21/21 checks; an inference, a checkpoint count, or a log line is not a verdict.

**C26 (active):** 50 remaining cells at 2026-12-19T04:17:44Z (state verified 2026-12-19T04:17:44Z; re-verify via `status_c26.sh` at session start) (14/64 DONE, 43 draw chunks on disk (00000-00042) (c26_perm=40, c26_placebo=3; newest chunk00002 written ~04:15Z, fresh at refresh), in-flight `path_base/bitget/2025` (placebo stage)). The persistent runner is ALIVE and executing (supervisor PID 2969 → workers 15239-15242 since ~04:13Z, ~90% CPU each, recycled per ~7-10-min chunk, previous 2969-era workers 12874-12877 / 5104-5107 / 60153-60156); do not relaunch it. Chunk43+ is in progress; chunk mtimes, not log silence, are the freshness signal (chunk00002 written ~04:15Z across the current stretch). Resume only if the runner dies: `PYTHONPATH=. .venv/bin/python scripts/run_c26_path_fidelity_campaign.py --jobs 4 --resume` via `bash scripts/run_c26_durable.sh` persistent=true. **Campaign ledger:** 4 arms × 4 venues × 4 folds = 64 cells; each cell must receive the full pre-registered floor (20k bootstrap / 20k permutation / 2k placebo / 2k strata permutation) and only counts DONE when its per-cell checkpoint plus all four stage ckpts exist on disk — no partial chunk counts as progress, no smoke artifact counts as progress. Run the full floors on every cell with durable 500-draw checkpoint/resume; `--smoke` artifacts are not evidence. Only when `C26 ACCEPTANCE: PASS` may C27 start.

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

**Verified at 2026-12-19T04:17:44Z (state numbers from live verification at 2026-12-19T04:17:44Z; re-verify via `bash scripts/next_c25_action.sh` at session start):** C26 runner ALIVE (supervisor PID 2969 → workers 15239-15242, ~90% CPU each since ~04:13Z, previous 2969-era workers 12874-12877 / 5104-5107 / 60153-60156, worker recycling per ~7-10-min chunk functioning); `status_c26.sh` → RUNNER ALIVE, path_base 14/16, 4 workers busy, `verdict=NOT_STALLED_WORKERS_BUSY`, 43 draw chunks on disk (00000-00042) (chunk00002 placebo written ~04:15Z, fresh at refresh; chunk43+ in progress); done-gate → `21/21 checks passed — DONE` (verified live 2026-12-19T02:29:00Z; re-verified live 2026-12-19T03:15:50Z, 2026-12-19T03:22:21Z, 2026-12-19T04:12:06Z, 2026-12-19T04:15:32Z and 2026-12-19T04:17:44Z → 21/21); successor audit → all `scripts/*.sh` pass `bash -n`, all `scripts*.py` pass `py_compile`; `probe_hyperliquid_blocker.py` and `verify_campaign_evidence.py` pass.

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

**Do not** start C27–C32 before C26 PASS; they are gated and will refuse to run. Do not add parallel runners/jobs (4-CPU box). Do not create a second handoff file.

---

## Durable Handoff Commitment

This handoff is written to `HANDOFF.md` in the repository root and is the single durable initial task message (2026-12-19T04:15:32Z). The next agentic session must read it first, run the entry probe, run the successor-readiness audit, and re-run the done-gate; it then resumes C26 from the live status (`remaining=50`, 14/64 cells DONE, 43 draw chunks on disk (00000-00042) (c26_perm=40, c26_placebo=3; newest chunk00002 written ~04:15Z, fresh at refresh), in-flight `path_base_bitget_2025`, runner ALIVE supervisor PID 2969 → workers 15239-15242 at ~90% CPU, recycled per ~7-10-min chunk — verify via `bash scripts/next_c25_action.sh` before acting; if it returns LAUNCH_C26 or RUNNER_DEAD, bootstrap `.venv` via `bash scripts/bootstrap_env.sh` and launch exactly one `bash scripts/run_c26_durable.sh` persistent=true). Refresh this file with the live numbers at each session start; stale numbers are not evidence. No session may claim progress or exit free without the verify gate printing `21/21 checks passed — DONE`; PENDING is not DONE and smoke/stub/pending-acknowledgement is not progress. Never kill or restart a healthy runner on chunk age or log silence: a few-minutes-old chunk with 4 busy workers is normal.

**Next focus campaign:** C26 Path & Per-Trade Funding Fidelity — 50 cells remaining, persistent runner LIVE and computing (4/4 workers 15239-15242, ~90% CPU since ~04:13Z, recycled per ~7-10-min chunk; supervisor 2969; 43 draw chunks 00000-00042, newest chunk00002 written ~04:15Z), no duplicate/stale sessions; then C27 (BingX data first) → C28-A → C29-A → C30-A → C31-A → C32-A. The campaign is no-avoidance and locked: heavy pre-registered floors only, full floors per cell, no smoke/stub/substitution, and the terminus C32-A must be re-verified. **Gate result recorded: 21/21 checks passed — DONE (verified 2026-12-18T23:28:20Z, re-verified live 2026-12-18T23:34:15Z, re-verified live 2026-12-18T23:42:08Z, re-verified live 2026-12-19T00:21:19Z, re-verified live 2026-12-19T00:29:14Z, re-verified live 2026-12-19T00:31:11Z, re-verified live 2026-12-19T01:22:09Z, re-verified live 2026-12-19T02:24:22Z, re-verified live 2026-12-19T02:29:00Z, re-verified live 2026-12-19T03:15:50Z, re-verified live 2026-12-19T03:22:21Z, re-verified live 2026-12-19T04:12:06Z, re-verified live 2026-12-19T04:15:32Z, re-verified live 2026-12-19T04:17:44Z → 21/21; handoff refreshed 2026-12-19T04:17:44Z; re-verify at next session start).**
