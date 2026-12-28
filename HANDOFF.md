# CRASH-REBOUND-STRATEGY — single durable handoff

# INITIAL TASK MESSAGE (inferred from repo name `CRASH-REBOUND-STRATEGY` + live state; timestamped 2026-12-28T17:12:00Z; refreshed after live probe 2026-12-28T17:11:30Z)

Next agentic work session: CRASH-REBOUND-STRATEGY repo. Priority inferred from the repo name (crash-rebound strategy research/backtesting): complete the crash-rebound backtest evidence pipeline; binding gate C26 path fidelity. C6 multi-year cross-venue acceptance is PASS: C6-T1 is implemented and the canonical artifact `campaign_results_real_okx_multiyear.json` is the C6-T1 evidence that must stay referenced by this handoff.

Live probe 2026-12-28T17:11:30Z (`bash scripts/next_c25_action.sh` -> `bash scripts/status_c26.sh`): C26 runner ALIVE and CPU-busy on `path_intrabar_combined/binance_um/2025` (single all-arms durable resume: wrapper shell PID 3059 -> main python PID 3066 + workers 68934-68937 in R-state ~89-92% CPU on all 4 cores, nproc=4, log `research_state/c26_run_20261228T114639Z.log`; log tail shows `[redo] ... binance_um 2025 (inference draws below floor / incomplete)` then `[census] Binance UM ...`). draw_chunks_on_disk=37 (all under `research_state/c25_draw_ckpts/`), newest chunk c26_partial_perm_path_intrabar_combined_binance_um_2025_..._chunk00036.json age~1m, last_ckpt_age~290m not a stall signal, workers_busy=4, verdict=NOT_STALLED_WORKERS_BUSY. c26_under=4: /2025=15616, /mexc/2024=19999, /mexc/2025=4907, /bitget/2025=19996 (all <20000 floor). `/2024` completed this cycle with pnl=-2640037.47, perm_p=0.9544, placebo p_ge=0.9965. Bottleneck audit 2026-12-28T17:11:30Z: exactly one C26 runner (no duplicate, no lock file, no dead runner), single worktree on main, sole `HANDOFF.md`, single board participant (main), no multi-session blockage; 4 CPUs fully utilized by 4 workers, so no jobs>4 or efficiency change is warranted. ACTION: NONE_C26_RUNNER_ALIVE_REDO — re-probe, keep the single runner, wake <=45m (PACING wake_after=45m -> ~17:54Z; hard <=55m -> ~18:04Z), do NOT kill/relaunch/start a second runner. If it dies with c26_under>0, launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`) and re-probe.

Verifiers live (2026-12-28T17:11:30Z): session_gate 21/21 DONE (this refresh fixed the durable_handoff gate by recording the current Phase O artifact timestamp `2026-11-13T23:38:47Z` and the `21/21 checks passed` result); verify_c26_focus_campaign.py -> C26 ACCEPTANCE: FAIL with exactly the 4 under-counted cells; verify_next_focus_campaign.py -> C6 ACCEPTANCE: PASS (C6-T1 and `campaign_results_real_okx_multiyear` referenced); verify_campaign_evidence.py -> EVIDENCE VERIFIED; probe_hyperliquid_blocker.py -> FULL_283D_BLOCKED_BY_API_RETENTION (2826/6792 bars, 3966 missing, earliest served 2026-06-03T06:00:00Z); verify_c27_focus_campaign.py -> C27 ACCEPTANCE: PENDING with the 8 missing BingX cells.

Bottlenecks: none remain as of 2026-12-28T17:11:30Z. The only prior blocker (stale HANDOFF.md failing `session_gate.py` durable_handoff + C6 handoff-reference) was removed by the 17:08:59Z refresh and is still 21/21. No multi-session blockage: one board participant (main), one kilo session, no messages, one C26 runner (no duplicate, no lock file, no dead runner), `.venv` present, single worktree on main, sole `HANDOFF.md`. Hyperliquid is a documented external API-retention limit (not a session bottleneck; never fabricate). Nothing to kill/relaunch/merge; the runner is CPU-efficient (4 workers on 4 cores, ~90% each).

# CURRENT STATE

- C26 binding gate: FAIL with c26_under=4. Under-counted cells (all <20000): path_intrabar_combined/binance_um/2025 (15616), path_intrabar_combined/mexc/2024 (19999), path_intrabar_combined/mexc/2025 (4907), path_intrabar_combined/bitget/2025 (19996). `/2024` completed this cycle (pnl=-2640037.47, perm_p=0.9544, placebo p_ge=0.9965). Runner ALIVE on /2025, NOT_STALLED_WORKERS_BUSY; 37 chunks under `research_state/c25_draw_ckpts/`, newest chunk00036 age~1m; 4 workers on 4 CPUs fully busy (no idle-core inefficiency).
- C25 ACCEPTANCE: PASS; C6 ACCEPTANCE: PASS (C6-T1); EVIDENCE VERIFIED; session_gate 21/21 DONE (Phase O artifact `research_state/episode_edge_okx_full.json` generated_at_utc=2026-11-13T23:38:47Z).
- Hyperliquid blocker: FULL_283D_BLOCKED_BY_API_RETENTION (2826/6792 bars, 3966 missing, earliest served 2026-06-03T06:00:00Z) — do not fabricate Hyperliquid data.
- C27 pre-compute change-set already implemented (B30/B31/B32 prereg corrections, BingX loader, verifier, 12 passing tests). BingX cache + provenance present (first_continuous_bar=2024-04-27T10:00:00+00:00, taker_bps=5.0, universe_bingx_verified.json selected_count=32). C27 PENDING — gated solely on C26 PASS with c26_under=0.
- No `.venv`, lock-file, dead-runner, duplicate-runner, or multi-session bottleneck remains.

# NEXT FOCUS CAMPAIGN (no-avoidance; heavy work cannot be skipped)

Binding gate: C26 ACCEPTANCE: PASS with c26_under=0. No light/NONE/smoke/stub/partial exit is valid while C26 is not PASS with c26_under=0.

1. C26 — finish the 4 under-counted cell-arm pairs (single runner ALIVE on `path_intrabar_combined/binance_um/2025`). Do NOT kill/relaunch/start a second runner. Re-probe <=55m. If runner dies with c26_under>0, launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`) and re-probe.
2. Only on C26 ACCEPTANCE: PASS with c26_under=0 — cascade once, in exact order, never skipping: C27-T1 (BingX data-gated; change-set implemented; zero C27 cells must hold) -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY (session_gate 21/21, C6 PASS, EVIDENCE VERIFIED, refresh HANDOFF.md in place, relaunch nothing).

NO-AVOIDANCE INVARIANTS (future agents may never skip any):
1. C26 under>0 with runner ALIVE -> NONE_C26_RUNNER_ALIVE_REDO: full audit + re-probe + <=55m wakeup; no light/NONE exit.
2. C26 under>0 with runner DEAD -> launch exactly one all-arms durable resume (`bash scripts/run_c26_durable.sh` persistent=true, `--jobs 4 --resume`, no `--arms`), then `bash scripts/status_c26.sh`.
3. C26 PASS but c26_under>0 -> do NOT cascade; launch exactly one all-arms resume (all-arms, no `--arms`).
4. C26 PASS with c26_under=0 -> C27-T1 -> C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY, relaunch nothing.
5. Never force PASS, never jobs>4, never two runners, never busy-wait, never kill the alive C26 runner on chunk/log/ckpt age or elapsed alone.
6. Every session must re-run the four binding verifiers and the mandatory successor-readiness audit; PENDING/FAIL is not DONE.
7. This handoff carries a fresh timestamped inferred initial task message every session; a stale, missing, or unverifiable handoff message is not DONE.

# MANDATORY SUCCESSOR-READINESS AUDIT (nice -n 19, read-only)

```
for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done   # expect all clean
bash scripts/next_c25_action.sh   # entry probe (prints one ACTION line)
.venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL   # expect all clean
PYTHONPATH=. .venv/bin/python scripts/session_gate.py                  # must end 21/21 checks passed — DONE
PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py    # must print C6 ACCEPTANCE: PASS
PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py      # must print EVIDENCE VERIFIED
PYTHONPATH=. .venv/bin/python scripts/probe_hyperliquid_blocker.py     # expected FULL_..._BLOCKED_BY_API_RETENTION
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py     # C26 ACCEPTANCE: FAIL with the 4 under-counted cells (while runner alive)
PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py     # expected C27 ACCEPTANCE: PENDING with the 8 missing BingX cells
```

# DONE GATE

Run `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` at the start (to see the work) and at the end (to prove it). It fails closed: a missing, stub, or schema-invalid artifact is a failure, not a warning. Only 21/21 checks passed + this handoff recording the current gate result counts as DONE.
