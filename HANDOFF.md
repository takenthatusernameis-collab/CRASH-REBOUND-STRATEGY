# INITIAL TASK MESSAGE (timestamped 2026-12-27T13:33:05Z)

Next agentic work session: CRASH-REBOUND-STRATEGY repo. Priority = complete the crash-rebound backtest evidence pipeline.
Initial task: (1) Re-probe `bash scripts/next_c25_action.sh`; (2) if C26 runner alive, do nothing and wait <=55m; if dead with c26_under>0, launch exactly one all-arms resume (`scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`); (3) only when `verify_c26_focus_campaign.py` prints PASS with c26_under=0, unlock C27-T1. Never fabricate Hyperliquid data; never relabel OKX. Run session_gate.py 21/21 at start and end. Hyperliquid full 283d stays NOT_RUN until verified archive arrives.

# CRASH-REBOUND-STRATEGY — single durable handoff

## 2026-12-27T13:33Z CURRENT (single durable handoff) — .venv present; C26 runner ALIVE all-arms `--jobs 4 --resume` (no `--arms`), c26_under=10 redo in progress and actively progressing. The live redo cell is `path_intrabar_adverse_first/binance_um/2024`: newest chunk `c26_partial_perm_path_intrabar_adverse_first_binance_um_2024_20261119T121500Z_chunk00012.json` (advanced from chunk00011 since the 13:26Z probe). C26 log `research_state/c26_run_20261227T122355Z.log` shows `[redo] path_intrabar_adverse_first binance_um 2024 (inference draws below floor / incomplete)` and `[census] Binance UM: events=312 signal_pass=140 trades=55 matched=55 unexplained=67`; wrapper PID 3121 S-state + main python PID 3131 Sl-state + 4 workers R-state PID 16147/16148/16149/16150 ~93% CPU; exactly one C26 runner. Entry probe `bash scripts/next_c25_action.sh` re-ran -> RUNNER ALIVE (C26), C25 ACCEPTANCE: PASS, C26 ACCEPTANCE: FAIL under-count, remaining=10, c26_under=10, draw_chunks_on_disk=43, c26_perm=43 c26_placebo=0, in_flight=path_intrabar_adverse_first_binance_um_2024, STALL: workers_busy=4 verdict=NOT_STALLED_WORKERS_BUSY, PACING: remaining=10 draw_chunks=43 wake_after=55m (>6 cells left; re-check <=55m; 360-min job ceiling caps pacing; CI cron is the durable scheduler), ACTION NONE_C26_RUNNER_ALIVE_REDO. Handoff gate 21/21 verified; syntax audit clean (bash 32/32, py 107/107).

### INFERRED INITIAL TASK MESSAGE (repo-name-priority, timestamped 2026-12-27T13:33Z) — START HERE

Run `bash scripts/next_c25_action.sh` first. It is the single binding action probe and prints one ACTION line.

- `RUNNER: ALIVE (active campaign C26)` + `C26 ACCEPTANCE: FAIL` + `c26_under=10` -> `NONE_C26_RUNNER_ALIVE_REDO`: do NOT relaunch, kill, or start a second runner. Run the mandatory successor-readiness audit, re-probe, arm a <=55m wakeup, and let the alive all-arms runner (`--jobs 4 --resume`, no `--arms`) finish the 10 under-counted cell-arm pairs. At 13:33Z the probe shows the runner actively writing the live cell `path_intrabar_adverse_first/binance_um/2024` (newest chunk chunk00012, draw_chunks=43) with 4 workers R ~93% CPU — log quiet and a stale-looking chunk are NOT evidence of a stall. Do not kill on log/chunk age or elapsed alone.
- `RUNNER: NOT ALIVE` + `c26_under>0` -> `LAUNCH_C26_RESUME`: start exactly one all-arms durable resume with `bash scripts/run_c26_durable.sh` (persistent=true; it bootstraps .venv if absent, refuses a duplicate, and execs `--jobs 4 --resume` with no `--arms`), then `bash scripts/status_c26.sh`.
- `C26 ACCEPTANCE: PASS` + `c26_under=0` -> cascade once: C27-T1 (BingX data-gated; if no cache the entry probe prints `ACQUIRE_C27_BINGX_DATA_FIRST`) -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> `CASCADE_COMPLETE_REVERIFY`.
- Never force PASS, never jobs>4, never two runners, never busy-wait. PENDING/FAIL is not DONE. Do not exit with a light/NONE status while C26 is under-counted and a runner is alive.

No explicit operator directions were present, so this message is inferred from the repository name **CRASH-REBOUND-STRATEGY** and the binding active gate **C26 path fidelity**. The durable deliverable is the crash-rebound strategy research campaign; its active gate is C26 path fidelity. The inferred initial task is: **finish the live C26 redo of the 10 under-counted cell-arm pairs, then obtain C26 ACCEPTANCE: PASS with c26_under=0; only then cascade once through C27-T1 -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY.** C6-T1 and campaign_results_real_okx_multiyear are complete; C13-C25 are complete; must not relaunch. Heavy work cannot be avoided. If the runner is dead with c26_under>0, launch exactly one all-arms durable resume. Never force PASS, never jobs>4, never two runners, never busy-wait. Binding evidence: run `scripts/verify_c26_focus_campaign.py`, `scripts/probe_hyperliquid_blocker.py`, `scripts/verify_campaign_evidence.py`, and `scripts/session_gate.py` (must end 21/21 checks passed — DONE).

### NEXT FOCUS CAMPAIGN / NO-AVOIDANCE (2026-12-27T13:33Z)

Active heavy work, in order: **C26 (finish the 10 under-counted cell-arm pairs; runner ALIVE and progressing — newest chunk chunk00012 of path_intrabar_adverse_first/binance_um/2024, draw_chunks=43, workers ~93% CPU and NOT_STALLED_WORKERS_BUSY) -> only on C26 ACCEPTANCE: PASS with c26_under=0: **C27-T1 (BingX data-gated; first action `next_c25_action.sh` prints `ACQUIRE_C27_BINGX_DATA_FIRST` when `research_state/cache/bingx_1h_*` is absent) -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY.**

C27-T1 detail: gates 1-4 of `research_state/c27_retention_decision_20261212T203544Z.*` at C26 PASS, in order: (2) `scripts/fetch_bingx_perp_archive.py` (modeled on `fetch_mexc_perp_archive.py`), then `derive_verified_universe.py --require-complete-manifest`; `first_continuous_bar` from coverage/provenance only. No history reaching 2024 => STOP, record the BingX blocker closeout. Never substitute spot, never trim folds silently, never edit a prereg. (3) ONE pre-compute change-set (B30 anchor determinism re-run, B31 PRIMARY/REOPENS fix, BingX loader + recorded taker bps, FOLDS 2024PARTIAL/2025/2026YTD, new TS, `test_c27_campaign.py`); (4) tests + session_gate 21/21 nice'd, zero cells; (5) launch via `bash scripts/run_c27_durable.sh`, then `bash scripts/status_c27.sh`. KuCoin/2023 prereg stays CLOSED untouched; do not re-probe retention or re-draft.

C28-A..C32-A: launch exactly one runner per direction with `bash scripts/run_c28_durable.sh --direction c28-a` (etc.) and monitor with `bash scripts/status_c28.sh --direction c28-a` (etc.); the entry probe handles the lazy gates and only launches when the predecessor is PASS. C32-A PASS -> `CASCADE_COMPLETE_REVERIFY`: run session_gate (21/21), verify_next_focus_campaign (C6 PASS), verify_campaign_evidence (EVIDENCE VERIFIED), refresh HANDOFF.md in place, relaunch nothing.

**NO-AVOIDANCE INVARIANTS (future agents may never skip any):**
1. C26 under>0 with runner ALIVE -> `NONE_C26_RUNNER_ALIVE_REDO`: full audit + re-probe + <=55m wakeup; no light/NONE exit.
2. C26 under>0 with runner DEAD -> launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`), then `bash scripts/status_c26.sh`.
3. C26 PASS but c26_under>0 -> do NOT cascade; launch exactly one all-arms resume (all-arms, no `--arms`).
4. C26 PASS with c26_under=0 -> cascade once (C27-T1 -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY), relaunch nothing.
5. Never force PASS, never jobs>4, never two runners, never busy-wait, never relaunch completed C6/C13-C25, never kill the alive C26 runner on chunk/log age or elapsed alone.
6. Every session must re-run the four binding verifiers and the mandatory successor-readiness audit; PENDING/FAIL is not DONE. The entry probe `scripts/next_c25_action.sh` itself enforces this (NONE branches carry the audit + <=55m wakeup; no branch exits free).

**HEAVY WORK MANDATE:** ALIVE with c26_under>0 -> `NONE_C26_RUNNER_ALIVE_REDO`: full audit + re-probe + <=55m wake, no light exit. DEAD with c26_under>0 -> launch exactly one all-arms durable resume, then status_c26.sh. C26 PASS with c26_under>0 -> do NOT cascade; launch exactly one all-arms resume. C26 PASS with c26_under=0 -> cascade once. Never force PASS, never jobs>4, never two runners, never busy-wait.

### THE 10 UNDER-COUNTED CELL-ARM PAIRS CURRENTLY BEING REDONE BY THE ALIVE RUNNER
path_intrabar_adverse_first/binance_um/2024 (live redo start; newest chunk chunk00012),
path_intrabar_adverse_first/binance_um/2025,
path_intrabar_adverse_first/mexc/2024,
path_intrabar_adverse_first/mexc/2025,
path_intrabar_adverse_first/bitget/2025,
path_intrabar_combined/binance_um/2024,
path_intrabar_combined/binance_um/2025,
path_intrabar_combined/mexc/2024,
path_intrabar_combined/mexc/2025,
path_intrabar_combined/bitget/2025.
(Completed since 05:00Z: path_funding_trade/mexc/2024, path_funding_trade/mexc/2025, path_funding_trade/bitget/2025, path_intrabar_adverse_first/okx/2026YTD — removed from the under-counted list. The runner redoes in order; the first redo is the long in-flight cell, so c26_under stays 10 until it writes the new verdict/ckpt.)

### BOTTLENECK AUDIT & REMOVAL (2026-12-27T13:33Z)
- Handoff gate: 21/21 checks passed (re-run at 13:23:20Z; rerun on every branch to confirm).
- Missing .venv bottleneck: none — .venv present and bootstrapped; C26 wrapper would self-bootstrap if absent.
- Exactly one C26 runner alive (wrapper PID 3121 S-state + main python PID 3131 Sl-state + 4 workers R-state PID 16147-16150 ~93% CPU at 13:33Z, all-arms `--jobs 4 --resume`, no `--arms`; workers respawn per chunk so re-probe rather than trust PIDs). No duplicate/zombie/second runner; no C27-C32 runner; no lock files; no other blocked/inefficient session visible (board participants: main only; single git worktree; only the current kilo process is a session). Sole HANDOFF.md; the tracked file `0` is a stale `workers_busy` marker, not a handoff and not read by any probe. Nothing killed or relaunched. The 10 under-counted pairs are the runner's live redo targets, not a handoff defect — never force PASS.
- Syntax audit clean: bash -n 32/32 scripts, py_compile 107/107 scripts (current glob; the old 109/109 count is stale/superseded — current `ls scripts/*.py` is 107).
- Entry-probe invocation: use `bash scripts/next_c25_action.sh`; it is a bash script. Invoking it with `.venv/bin/python` raises `SyntaxError: invalid decimal literal` at line 180 (`for f in 2023 ...`) — an invocation error, not a repo defect; the bash path prints the full action.
- C26 verifier correctly reports 10 under-counted pairs (permutation draws below the 20000 floor); those are the live redo targets. Never force PASS.
- No C26 resume is needed while the alive runner is making steady progress; launching a second all-arms resume would duplicate compute. At 13:33Z the newest chunk advanced to chunk00012 (from chunk00011 at the last probe) and workers are R-state ~93% CPU — this is an actively-writing long chunk, not a transition or stall. Do not kill on age/elapsed alone. Re-probe; if the log/chunk stream stalls >55m or the verdict becomes `INVESTIGATE_*` + ALIVE, run `bash scripts/status_c26.sh` and `ps` and investigate that condition; never kill on age/elapsed alone.
- Bottleneck removal conclusion: the only "blockage" is C26's 10 live redo cells, which the single healthy runner is actively clearing (workers ~93% CPU; draw_chunks progressed, newest chunk advanced chunk00011->chunk00012). The correct bottleneck action is to let it finish and never duplicate it. No dead/lock/venv/entry-probe bottleneck remains, and no second session is blocked or inefficient. If the runner dies with c26_under>0, launch exactly one all-arms resume; if alive, do nothing.

### SESSION VERIFICATION (2026-12-27T13:33Z)
- `bash scripts/next_c25_action.sh` -> RUNNER: ALIVE (C26), C25 ACCEPTANCE: PASS / C26 ACCEPTANCE: FAIL; remaining=10 skipped_unavailable_funding=8 draw_chunks_on_disk=43 c26_under=10 (c25_perm=0 c25_placebo=0 c26_perm=43 c26_placebo=0) in_flight=path_intrabar_adverse_first_binance_um_2024 newest_chunk_cell=path_intrabar_adverse_first_binance_um_2024; STALL: newest_chunk=...chunk00012.json workers_busy=4 verdict=NOT_STALLED_WORKERS_BUSY; PACING: remaining=10 draw_chunks=43 wake_after=55m; ACTION: NONE_C26_RUNNER_ALIVE_REDO.
- C26 runner alive and progressing: wrapper PID 3121 + main python PID 3131 Sl-state + 4 workers R-state PID 16147-16150 ~93% CPU at 13:33Z, `--jobs 4 --resume`, NO --arms; log shows the live redo at path_intrabar_adverse_first/binance_um/2024 with census and newest chunk chunk00012; 10 under-counted cells being redone in order, with the first redo actively writing. Cadence historically ~5m/chunk; this is the expected heavy redo, not a stall. Re-probe on completion or if the log/chunk stream stalls >55m.
- Session gate re-run -> 21/21 checks passed — DONE. `verify_next_focus_campaign.py` -> C6 ACCEPTANCE: PASS. `verify_campaign_evidence.py` -> EVIDENCE VERIFIED (4 checks). `probe_hyperliquid_blocker.py` -> FULL_283D_BLOCKED_BY_API_RETENTION (expected retention limit; rewrote research_state/hyperliquid_retention_probe.json: 2855/6792 bars served, 3937 missing, earliest 2026-06-02T01:00:00Z). `verify_c26_focus_campaign.py` -> C26 ACCEPTANCE: FAIL with exactly the 10 listed cells (live redo targets; four verdict files still missing and will be rewritten by the runner at completion). Syntax audit -> bash 32/32, py 107/107 clean.
- Bottleneck check: exactly one C26 runner (wrapper 3121 + main python 3131 + workers 16147-16150; no duplicate/zombie/second runner), no C27-C32 runner started, .venv present, no lock files, no other blocked/inefficient session visible, sole HANDOFF.md, single worktree. Nothing to kill or relaunch. Next action remains: let the runner finish; when it exits and c26_under>0, launch exactly one all-arms resume; only `verify_c26_focus_campaign.py` -> PASS with c26_under=0 unlocks C27-T1. Re-probe on completion or if the log/chunk stream stalls >55m.

### MANDATORY SUCCESSOR-READINESS AUDIT (nice -n 19, read-only, run on NONE/LAUNCH branches)
```
for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done          # expect 32/32 clean
.venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL         # expect 107/107 clean
PYTHONPATH=. .venv/bin/python scripts/session_gate.py                         # must end 21/21 checks passed — DONE
PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py           # must print C6 ACCEPTANCE: PASS
PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py             # must print EVIDENCE VERIFIED
PYTHONPATH=. .venv/bin/python scripts/probe_hyperliquid_blocker.py            # expected FULL_..._BLOCKED_BY_API_RETENTION
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py            # while runner alive: C26 ACCEPTANCE: FAIL with 10 under-counted cells
```

Re-probe is always mandatory; rewrite HANDOFF.md only on branch/verdict/cell change, integrity fix, or age >=55m (anti-churn rule #40) — this refresh is the explicit operator-requested timestamp/evidence update at 2026-12-27T13:33Z with progress (newest chunk chunk00011->chunk00012, workers ~92%->~93% CPU) but no verdict/cell change beyond the live redo; it records that the runner is still actively writing the live cell (`in_flight=path_intrabar_adverse_first_binance_um_2024`, newest chunk chunk00012) while staying NOT_STALLED_WORKERS_BUSY, so a future agent does not kill the healthy runner on log/chunk age/elapsed. The bottleneck audit confirms no dead/lock/venv/entry-probe bottleneck and no second blocked/inefficient session; the only remaining work is the 10 live C26 redo cells, which the single runner is clearing. The durable scheduler is the CI */5 cron + successor sessions; a <=55m wakeup is only a same-session courtesy.

### DONE GATE
Run `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` at the start (to see the work) and at the end (to prove it). It fails closed: a missing, stub, or schema-invalid artifact is a failure, not a warning. Only 21/21 checks passed + this handoff recording the current gate result and Phase O timestamp 2026-11-13T23:38:47Z counts as DONE.