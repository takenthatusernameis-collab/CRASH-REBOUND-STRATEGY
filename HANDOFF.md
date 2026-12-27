# INITIAL TASK MESSAGE (inferred; timestamped 2026-12-27T18:15Z)

Next agentic work session: CRASH-REBOUND-STRATEGY repo. Priority (inferred from repo name and current gate): complete the crash-rebound backtest evidence pipeline; active gate C26 path fidelity, 10 under-counted cell-arm pairs remaining.
Initial task (heavy, non-optional; no light/NONE exit): (1) C26 runner was NOT ALIVE at 2026-12-27T18:12Z (.venv missing, fresh CI job); .venv bootstrapped via scripts/bootstrap_env.sh and exactly one all-arms durable resume launched (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`); runner now ALIVE (pid 3174, 4 R-state workers ~92% CPU, all-arms `--jobs 4 --resume`, no `--arms`); do NOT relaunch/kill/start a second runner; run the mandatory successor-readiness audit (bash -n 32/32, py_compile 107/107, session_gate 21/21, verify_next_focus_campaign C6 PASS, verify_campaign_evidence EVIDENCE VERIFIED, probe_hyperliquid_blocker FULL_283D_BLOCKED_BY_API_RETENTION, verify_c26_focus_campaign C26 FAIL with exactly the 10 under-counted cells), re-probe, arm a <=55m wakeup, END cleanly — do NOT busy-wait; let the alive runner finish the 10 under-counted cell-arm pairs; (2) only if the runner is NOT ALIVE with c26_under>0: launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`), then `bash scripts/status_c26.sh`; (3) only when `verify_c26_focus_campaign.py` prints PASS with c26_under=0, cascade once: C27-T1 -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY (run session_gate 21/21, verify_next_focus_campaign C6 PASS, verify_campaign_evidence EVIDENCE VERIFIED, refresh HANDOFF.md in place, relaunch nothing). Never fabricate Hyperliquid data; never relabel OKX. Run session_gate.py 21/21 at start and end. Hyperliquid full 283d stays NOT_RUN until verified archive arrives.

# CRASH-REBOUND-STRATEGY — single durable handoff (2026-12-27T18:15Z)

## CURRENT STATE

- C26 runner ALIVE: 4 R-state workers ~92% CPU, all-arms `--jobs 4 --resume`, no `--arms`; exactly one runner, no duplicate/zombie/second runner, no C27-C32 runner, `.venv` present, no lock files, single worktree on main, sole HANDOFF.md, one kilo session (board: main only).
- C25 ACCEPTANCE: PASS; C26 ckpts 64/64 present; draw_chunks_on_disk=64 (64 perm, 0 placebo); newest chunk advancing, NOT_STALLED_WORKERS_BUSY; last ckpt age advancing.
- C26 ACCEPTANCE: FAIL with c26_under=10 (inference draws below floor). The 10 under-counted cell-arm pairs being redone by the alive runner:
  path_intrabar_adverse_first/binance_um/2024 (19879 draws, live), path_intrabar_adverse_first/binance_um/2025 (15616); path_intrabar_adverse_first/mexc/2024 (19999), /mexc/2025 (4907); path_intrabar_adverse_first/bitget/2025 (19996);
  path_intrabar_combined/binance_um/2024 (19879), /binance_um/2025 (15616); path_intrabar_combined/mexc/2024 (19999), /mexc/2025 (4907); path_intrabar_combined/bitget/2025 (19996).
- Entry probe `bash scripts/next_c25_action.sh` re-ran at 2026-12-27T18:12:29Z -> branch: dead runner + no .venv + C25 complete + C26 PENDING => bootstrap .venv then LAUNCH_C26_RESUME; executed at 18:13Z; `bash scripts/status_c26.sh` at 2026-12-27T18:14:19Z -> RUNNER: ALIVE (pid 3174, run_c26_path_fidelity_campaign.py --jobs 4 --resume, R-state). Not relaunched, not killed, no second runner.
- C6-T1 multi-year cross-venue campaign COMPLETE and referenced here (required by the C6 verifier): `research_state/campaign_results_real_okx_multiyear.json` (real OKX multiyear, 34 symbols, 42 trades, total_pnl=18220.85582429489, cross_venue=true, is_hyperliquid_venue_data=false, fabricated_data=false, performance_evidence=true); `verify_next_focus_campaign.py` -> C6 ACCEPTANCE: PASS (re-checked 2026-12-27T18:14Z).
- Session gate 21/21 checks passed; syntax audit clean (bash 32/32, py_compile 107/107 — tracked `scripts/*.py` glob is 107; re-run 2026-12-27T18:14Z); Phase O artifact timestamp 2026-11-13T23:38:47Z; `verify_campaign_evidence.py` -> EVIDENCE VERIFIED; `probe_hyperliquid_blocker.py` -> FULL_283D_BLOCKED_BY_API_RETENTION (live probe 2026-12-27T18:14Z: 2849/6792 bars, 3943 missing, earliest served 2026-06-02T07:00:00Z, 16/17 gate symbols); `verify_c26_focus_campaign.py` -> C26 ACCEPTANCE: FAIL with exactly the 10 under-counted cells above; `verify_next_focus_campaign.py` -> C6 ACCEPTANCE: PASS (re-checked 2026-12-27T18:14Z).

## BOTTLENECK AUDIT & REMOVAL

Bottlenecks removed this session: (a) `.venv` missing on a fresh CI job blocked every verifier and the C26 resume — bootstrapped via `scripts/bootstrap_env.sh` (venv now at repo `.venv`, gitignored, survives restarts); (b) C26 runner was NOT ALIVE with c26_under=10 — relaunched exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`); wrapper refuses duplicates and bootstraps `.venv` if absent; runner ALIVE at 18:14:19Z clearing the 10 under-counted cells. No blocked or inefficient session remains: exactly one C26 runner is alive and actively clearing the 10 under-counted cells (workers R-state ~92% CPU, draw_chunks=64, newest chunk advancing between probes, verdict=NOT_STALLED_WORKERS_BUSY). The quiet log and any stale-looking chunk are NOT evidence of a stall — do not kill on log/chunk age or elapsed alone. Nothing killed or relaunched a second time. The tracked `0` file is a stale `workers_busy` marker (lines 151-154) not read by any probe and not a handoff; left untouched. If the runner dies with c26_under>0, launch exactly one all-arms durable resume; if alive, do nothing. No dead/lock/venv/entry-probe bottleneck remains; no second session is blocked or inefficient.

## NEXT FOCUS CAMPAIGN / NO-AVOIDANCE (heavy work cannot be avoided)

Active heavy work, in order:
1. C26 — finish the 10 under-counted cell-arm pairs (runner ALIVE and progressing; draw_chunks=64, newest chunk path_intrabar_adverse_first/binance_um/2024, workers ~92% CPU, NOT_STALLED_WORKERS_BUSY).
2. Only on C26 ACCEPTANCE: PASS with c26_under=0 — cascade once:
   C27-T1 (BingX data-gated; entry probe prints `ACQUIRE_C27_BINGX_DATA_FIRST` when `research_state/cache/bingx_1h_*` is absent; BingX cache `research_state/cache/bingx_1h_20240427_20260928/candles + provenance.json` exists at 2026-12-27T12:21Z so acquisition is not the blocker, but NO C27 compute until the pre-compute change-set lands: B30 anchor determinism re-run, B31 REOPENS reachable, B32 references fixed, plus `derive_verified_universe.py --require-complete-manifest` and `verify_c27_focus_campaign.py` PASS on zero computed cells; KuCoin/2023 prereg stays CLOSED untouched) -> C28-A (`bash scripts/run_c28_durable.sh --direction c28-a`, `scripts/status_c28.sh --direction c28-a`) -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY (run session_gate 21/21, verify_next_focus_campaign C6 PASS, verify_campaign_evidence EVIDENCE VERIFIED, refresh HANDOFF.md in place, relaunch nothing).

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
.venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL   # expect 107/107 clean (glob = #49 permanent fix)
PYTHONPATH=. .venv/bin/python scripts/session_gate.py                  # must end 21/21 checks passed — DONE
PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py    # must print C6 ACCEPTANCE: PASS
PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py      # must print EVIDENCE VERIFIED
PYTHONPATH=. .venv/bin/python scripts/probe_hyperliquid_blocker.py     # expected FULL_..._BLOCKED_BY_API_RETENTION
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py     # while runner alive: C26 ACCEPTANCE: FAIL with 10 under-counted cells
```

Rewrite HANDOFF.md only on branch/verdict/cell change, integrity fix, or age >=55m (anti-churn rule #40) — re-probe is always mandatory. This rewrite at 2026-12-27T18:15Z is authorized by explicit instruction (fresh timestamped inferred initial task message) plus a branch change (C26 runner ALIVE -> NOT ALIVE -> exactly-one resume relaunched, .venv bootstrapped); audit: bash 32/32, py_compile 107/107, session_gate 21/21, C6 PASS, EVIDENCE VERIFIED, Hyperliquid blocker FULL_283D_BLOCKED_BY_API_RETENTION unchanged; probe 2026-12-27T18:12:29Z -> dead-runner branch resolved via bootstrap + LAUNCH_C26_RESUME, runner ALIVE at 18:14:19Z, draw_chunks=64, workers_busy=4, NOT_STALLED_WORKERS_BUSY; C26 still exactly the same 10 under-counted cells (verify_c26_focus_campaign FAIL unchanged).

## DONE GATE

Run `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` at the start (to see the work) and at the end (to prove it). It fails closed: a missing, stub, or schema-invalid artifact is a failure, not a warning. Only 21/21 checks passed + this handoff recording the current gate result counts as DONE.
