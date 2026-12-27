# INITIAL TASK MESSAGE (timestamped 2026-12-27T14:37:31Z)

Next agentic work session: CRASH-REBOUND-STRATEGY repo. Priority = complete the crash-rebound backtest evidence pipeline; active gate is C26 path fidelity.
Initial task: (1) Re-probe `bash scripts/next_c25_action.sh` (last: 2026-12-27T14:35:51Z -> RUNNER ALIVE, C25 ACCEPTANCE: PASS, C26 ACCEPTANCE: FAIL c26_under=10, live cell `path_intrabar_adverse_first/binance_um/2024`, newest chunk `chunk00017` age=6m, workers_busy=4, draw_chunks=49, ACTION=NONE_C26_RUNNER_ALIVE_REDO); (2) if C26 runner alive, do NOT relaunch/kill/start a second runner — run the mandatory successor-readiness audit, re-probe, arm a <=55m wakeup, and let the alive all-arms runner (`--jobs 4 --resume`, no `--arms`) finish the 10 under-counted cell-arm pairs; (3) if runner is dead with c26_under>0, launch exactly one all-arms durable resume (`scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`), then `bash scripts/status_c26.sh`; (4) only when `verify_c26_focus_campaign.py` prints PASS with c26_under=0, unlock C27-T1 -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. Never fabricate Hyperliquid data; never relabel OKX. Run session_gate.py 21/21 at start and end. Hyperliquid full 283d stays NOT_RUN until verified archive arrives.

# CRASH-REBOUND-STRATEGY — single durable handoff (2026-12-27T14:37:31Z)

## CURRENT STATE

- C26 runner ALIVE: wrapper PID 3121 (S-state) + main python PID 3131 (Sl-state) + 4 workers R-state PID 28971-28975 ~93% CPU (started 14:17, respawned after chunk00015), all-arms `--jobs 4 --resume`, no `--arms`, exactly one runner, no duplicate/zombie/second runner, no C27-C32 runner, `.venv` present, no lock files, single worktree on main, sole HANDOFF.md, one kilo session (board: main only).
- C25 ACCEPTANCE: PASS; C26 ckpts 64/64 present; draw_chunks_on_disk=49 (49 perm, 0 placebo); newest chunk `c26_partial_perm_path_intrabar_adverse_first_binance_um_2024_chunk00017.json` age=6m (chunk00016->chunk00017 advanced 14:29->14:32); last ckpt age=135m; verdict=NOT_STALLED_WORKERS_BUSY.
- C26 ACCEPTANCE: FAIL with c26_under=10 (inference draws below floor). The 10 under-counted cell-arm pairs are being redone by the alive runner in order:
  path_intrabar_adverse_first/binance_um/2024 (live), /2025; /mexc/2024, /2025; /bitget/2025;
  path_intrabar_combined/binance_um/2024, /2025; /mexc/2024, /2025; /bitget/2025.
- Entry probe `bash scripts/next_c25_action.sh` re-ran at 14:35:51Z -> ACTION NONE_C26_RUNNER_ALIVE_REDO.
- Session gate 21/21 checks passed at 14:36Z (re-run on every branch); syntax audit clean (bash 32/32, py_compile 107/107); Phase O artifact timestamp 2026-11-13T23:38:47Z; `verify_next_focus_campaign.py` -> C6 ACCEPTANCE: PASS; `verify_campaign_evidence.py` -> EVIDENCE VERIFIED.

## BOTTLENECK AUDIT & REMOVAL

No blocked or inefficient session: exactly one C26 runner is alive and actively clearing the 10 under-counted cells (workers R-state ~93% CPU, draw_chunks advancing, newest chunk age fresh 2m->6m between probes). The quiet log and a stale-looking chunk are NOT evidence of a stall — do not kill on log/chunk age or elapsed alone. Nothing killed or relaunched. The tracked `0` file is a stale `workers_busy` marker (lines 151-154) not read by any probe and not a handoff; left untouched. If the runner dies with c26_under>0, launch exactly one all-arms durable resume; if alive, do nothing. No dead/lock/venv/entry-probe bottleneck remains; no second session is blocked or inefficient.

## NEXT FOCUS CAMPAIGN / NO-AVOIDANCE (heavy work cannot be avoided)

Active heavy work, in order:
1. C26 — finish the 10 under-counted cell-arm pairs (runner ALIVE and progressing; draw_chunks=49, newest chunk chunk00017, workers ~93% CPU, NOT_STALLED_WORKERS_BUSY).
2. Only on C26 ACCEPTANCE: PASS with c26_under=0 — cascade once:
   C27-T1 (BingX data-gated; entry probe prints `ACQUIRE_C27_BINGX_DATA_FIRST` when `research_state/cache/bingx_1h_*` is absent) -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY (run session_gate 21/21, verify_next_focus_campaign C6 PASS, verify_campaign_evidence EVIDENCE VERIFIED, refresh HANDOFF.md in place, relaunch nothing).

NO-AVOIDANCE INVARIANTS (future agents may never skip any):
1. C26 under>0 with runner ALIVE -> `NONE_C26_RUNNER_ALIVE_REDO`: full audit + re-probe + <=55m wakeup; no light/NONE exit.
2. C26 under>0 with runner DEAD -> launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`), then `bash scripts/status_c26.sh`.
3. C26 PASS but c26_under>0 -> do NOT cascade; launch exactly one all-arms resume (all-arms, no `--arms`).
4. C26 PASS with c26_under=0 -> cascade once (C27-T1 -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY), relaunch nothing.
5. Never force PASS, never jobs>4, never two runners, never busy-wait, never relaunch completed C6/C13-C25, never kill the alive C26 runner on chunk/log age or elapsed alone.
6. Every session must re-run the four binding verifiers and the mandatory successor-readiness audit; PENDING/FAIL is not DONE. The entry probe enforces this (NONE branches carry the audit + <=55m wakeup; no branch exits free).

## MANDATORY SUCCESSOR-READINESS AUDIT (nice -n 19, read-only)

```
for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done   # expect 32/32 clean
.venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL   # expect 107/107 clean
PYTHONPATH=. .venv/bin/python scripts/session_gate.py                  # must end 21/21 checks passed — DONE
PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py    # must print C6 ACCEPTANCE: PASS
PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py      # must print EVIDENCE VERIFIED
PYTHONPATH=. .venv/bin/python scripts/probe_hyperliquid_blocker.py     # expected FULL_..._BLOCKED_BY_API_RETENTION
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py     # while runner alive: C26 ACCEPTANCE: FAIL with 10 under-counted cells
```

Rewrite HANDOFF.md only on branch/verdict/cell change, integrity fix, or age >=55m (anti-churn rule #40) — re-probe is always mandatory.

## DONE GATE

Run `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` at the start (to see the work) and at the end (to prove it). It fails closed: a missing, stub, or schema-invalid artifact is a failure, not a warning. Only 21/21 checks passed + this handoff recording the current gate result counts as DONE.
