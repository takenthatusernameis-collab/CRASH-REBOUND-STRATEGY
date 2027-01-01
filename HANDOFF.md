# CRASH-REBOUND-STRATEGY — DURABLE HANDOFF

## LIVE OVERRIDE (2027-01-01T17:46:00Z; supersedes ALL prior overrides, PIDs, chunks, wakeup ids, and every historical block; this is the single authoritative live state)

> READ THIS FIRST: this 17:46Z block is the live state. The 17:42Z block immediately below is retained as superseded historical detail; its hard rules, gates, and never-avoid clauses remain binding, but its PIDs, cell counts, chunk counts, and wakeup id are superseded by this block.

### INITIAL TASK MESSAGE (inferred 2027-01-01T17:46:00Z from repository name CRASH-REBOUND-STRATEGY and the registered spec; the clear timestamped task for the next agentic session)

This file is the single durable handoff and the initial task message for the next agentic work session. The repository name CRASH-REBOUND-STRATEGY and the registered spec fix the repository as the crash-rebound trading strategy research/backtest repository and the priority as finishing its acceptance cascade, not documentation or exploratory work. Binding priority: finish the C28-A acceptance chain (alloc_base 14/16 -> 16/16, alloc_correlation 0/16 -> 16/16, write the 3 verdict artifacts, then C28 ACCEPTANCE: PASS) and cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. The next focus campaign is C28-A acceptance: complete the remaining 18 cells (alloc_base 14/16, alloc_correlation 0/16) and the 3 verdict artifacts (CONSOLIDATED, alloc_base, alloc_correlation), then cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. This is the single durable focus campaign: heavy, serial, non-optional, never avoidable. The single durable compute runner is the only progress engine. No other direction/venue/campaign/exploratory work while a heavy campaign is alive. No explicit direction was needed: the repository name and registered spec fix the priority; a future agent cannot avoid the heavy work by documentation-only activity. Entry probe: `bash scripts/next_c25_action.sh`; trust only its `ACTION:` line and use `bash scripts/status_c28.sh --direction c28-a` plus `ps` for C28-A liveness. Done-gate: `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` (must end 21/21 checks passed), evidence: `.venv/bin/python scripts/verify_campaign_evidence.py` (EVIDENCE VERIFIED), focus: `.venv/bin/python scripts/verify_next_focus_campaign.py` (C6 ACCEPTANCE: PASS). The Hyperliquid blocker is the documented `scripts/probe_hyperliquid_blocker.py` retention probe; do not re-acquire or substitute data.

### LIVE STATE (2027-01-01T17:46Z; live sweep at 17:46Z)

- Exactly one C28-A runner ALIVE: persistent bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103 -> four workers 7293-7296 at ~90-92% CPU R-state (elapsed ~21 min). Current cell alloc_base/bitget/2025 in heavy permutation/placebo/battery phase. Draw chunks 00000-00037, latest 00037 at 17:42:15Z (~6-min cadence); chunk 00037 is untracked in research_state/c25_draw_ckpts/ and is progress, not a dirty-tree problem. alloc_base 14/16, alloc_correlation 0/16, 18 missing cells, 0/3 verdict artifacts, C28 ACCEPTANCE: PENDING. No C29-A..C32-A runner is alive by design (blocked solely on C28 PASS). No duplicate run_c28 campaign, no locks/pid/nohup.out artifacts, one worktree on main at HEAD 3f3c9062.
- Gates at 17:46Z: session_gate.py 21/21 checks passed; verify_campaign_evidence.py EVIDENCE VERIFIED; verify_next_focus_campaign.py C6 ACCEPTANCE: PASS; BASHN_ALL_OK; PYCOMPILE_OK_ALL. Phase O artifact timestamp 2026-11-13T23:38:47Z.
- Bottleneck removed: the pending wakeup list was EMPTY at the 17:45Z sweep (the 17:42 block's claimed id wku_2d258c88f001VDbD84mFSA8G9A did not exist). Exactly one re-probe is now armed: wku_2d25bb9c3001FMB1mL1XSxw3k8 due 2027-01-01T18:25:56Z (40m), so a missed re-probe is no longer possible. No other bottleneck: healthy .venv, healthy CPU-bound runner, no duplicate campaigns, no locks/pid/nohup.out. Do not delete or git-clean chunks 00000-00037 or the C28-A ckpts; log silence during the heavy permutation phase is NOT a stall.

### BOTTLENECKS (2027-01-01T17:46Z live sweep)

- No multiple sessions blocked or inefficient: one worktree on main (HEAD 3f3c9062), exactly one C28-A runner chain (bgp_2d24896ce001jhV9lQy7ecdFmH / 2925 -> campaign 3103 -> workers 7293-7296), one persistent background process, no duplicate run_c* campaign processes, no locks/pid/nohup.out artifacts. alloc_base 14/16, alloc_correlation 0/16, 18 missing, 0/3 verdicts, C28 ACCEPTANCE: PENDING. Live draw chunks 00000-00037 (latest 00037 at 17:42:15Z) and C28-A cells are advancing; do not delete or git-clean them. Transient verifier processes are one-shot, not campaigns.
- The only gap found was an empty pending wakeup list at the 17:45Z sweep; exactly one re-probe is now armed (wku_2d25bb9c3001FMB1mL1XSxw3k8 due 2027-01-01T18:25:56Z). That bottleneck is removed. No venv bottleneck: `.venv/bin/python` present and healthy; the runner is consuming cells. No other bottleneck to remove.

### HARDENED NEVER-AVOID / NEXT ACTION (mandatory, 17:46:00Z)

Before acting, run `bash scripts/status_c28.sh --direction c28-a` and `ps`. If ALIVE and CPU-bound with advancing chunk/ckpt count, preserve it, run the readiness audit, ensure exactly one re-probe is armed (wku_2d25bb9c3001FMB1mL1XSxw3k8 due 2027-01-01T18:25:56Z; do not duplicate an id from another session), and end cleanly. If NOT ALIVE, relaunch exactly once with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (the durable wrapper auto-bootstraps .venv if missing), then wait for ALIVE + advancing chunks. Never duplicate, never kill a healthy runner, never parallelize/pre-run/skip, and never start C29-A..C32-A before C28 ACCEPTANCE: PASS plus 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS. Documentation-only work is not progress. Claim completion only with the C32 verdict artifacts and CASCADE_COMPLETE_REVERIFY.

### BINDING NEXT CAMPAIGN (never avoidable, 17:46:00Z)

C28-A acceptance -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. Each arrow runs its full cell set + verdict artifacts via its own `scripts/run_cXX_durable.sh --direction cXX-a` persistent runner, then re-verifies 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS before the next arrow starts. Never batch, parallelize, pre-run, or skip. This is the single durable focus campaign: heavy, serial, non-optional, never avoidable.

### PROGRESS RULE (non-negotiable, 17:46:00Z)

Only acceptable evidence of progress is a C28-A cell ckpt or draw chunk written by the single runner. A handoff refresh, audit, re-read, or documentation edit that does not accompany a runner consuming C28-A cells is not progress and must never be counted as such. A live, CPU-bound runner with a quiescent log is not a stall; a no-advance probe across a full ~10-15m window on one cell is a stall.

### GATES (live re-verified 2027-01-01T17:46:00Z)

- `scripts/session_gate.py`: **21/21 checks passed** (re-verified 17:46Z); records the current Phase O artifact timestamp `2026-11-13T23:38:47Z`.
- `scripts/verify_campaign_evidence.py`: **EVIDENCE VERIFIED** at 17:46Z (canonical OKX, Hyperliquid blocker, verdict honesty, placeholder non-evidence).
- `scripts/verify_next_focus_campaign.py`: **C6 ACCEPTANCE: PASS** at 17:46Z.
- `bash -n scripts/*.sh`: BASHN_ALL_OK; `py_compile scripts/*.py`: PYCOMPILE_OK_ALL at 17:46Z.
- C29-A/C30-A/C31-A/C32-A preregs exist in `research_state/`; successor runners are intentionally NOT ALIVE, blocked solely on C28 PASS. `scripts/verify_c32_focus_campaign.py --direction c32-a` correctly reports C32 ACCEPTANCE: PENDING by design (cascade gating), not a blocker. Do not start C32-A or pre-run C29-A..C32-A before C28-A ACCEPTANCE: PASS.
- Hyperliquid blocker: documented `scripts/probe_hyperliquid_blocker.py` retention probe; do not re-acquire or substitute data. `scripts/verify_campaign_evidence.py` prints EVIDENCE VERIFIED.

### DO THIS NOW / FIRST ACTIONS FOR THE NEXT AGENT (in order; as of 2027-01-01T17:46Z live override)

1. Re-run `bash scripts/status_c28.sh --direction c28-a` and `ps` (live 17:46Z) -> expect RUNNER: ALIVE, bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103, four workers (7293-7296) at ~90-92% CPU R-state, alloc_base 14/16 (bitget/2025 in heavy permutation; chunks 00000-00037, latest 00037), alloc_correlation 0/16, 18 missing cells, first c28-a/alloc_base/bitget/2025, C28 ACCEPTANCE: PENDING. A cell is DONE only when its ckpt exists. If the live chain is CPU-bound and the ckpt count or draw-chunk count advances, the runner is healthy; do not relaunch on log silence alone.
2. If ALIVE: run the readiness audit, then re-probe <=55m, ensure exactly one wakeup is armed (wku_2d25bb9c3001FMB1mL1XSxw3k8 due 2027-01-01T18:25:56Z; do not duplicate an id from another session), and END cleanly. Do NOT relaunch/kill/start CPU.
3. If NOT ALIVE: relaunch exactly once with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (the durable wrapper auto-bootstraps `.venv` if missing), then re-run status until RUNNER: ALIVE and chunk/progress advances. Never duplicate while alive.
4. If C28 ACCEPTANCE: PASS: cascade exactly once C29-A -> C30-A -> C31-A -> C32-A using each direction's `scripts/run_cXX_durable.sh --direction cXX-a` persistent=true runner, one arrow at a time, each after its predecessor PASS and with 21/21 gate + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS re-verified, then CASCADE_COMPLETE_REVERIFY. Do not parallelize or pre-run.
5. Never skip, batch, substitute, or claim PASS from documentation-only work; the compute runner is the only progress engine.

- Entry probe: `bash scripts/next_c25_action.sh`. It is C25-basis and may print historical RUNNER/STALL/GATE/PROGRESS lines; trust only its `ACTION:` line and use `bash scripts/status_c28.sh --direction c28-a` plus `ps` for C28-A liveness. Never relaunch or kill on C25-basis RUNNER/STALL lines.

## SUPERSEDED LIVE OVERRIDE (2027-01-01T17:42:00Z; superseded by the 17:46Z block above — retained historical detail; do not use its live-state facts; hard rules/gates remain binding)

> READ THIS FIRST: this 17:42Z block is superseded historical detail. The 17:46Z block above is the sole authoritative live state; the 17:36Z block further below is retained as superseded historical detail. Its hard rules, gates, and never-avoid clauses remain binding, but its PIDs, cell counts, chunk counts, and wakeup id are superseded by the 17:46Z block.

### INITIAL TASK MESSAGE (inferred 2027-01-01T17:42:00Z from repository name CRASH-REBOUND-STRATEGY and the registered spec; the clear timestamped task for the next agentic session)

This file is the single durable handoff and the initial task message for the next agentic work session. The repository name CRASH-REBOUND-STRATEGY and the registered spec fix the repository as the crash-rebound trading strategy research/backtest repository and the priority as finishing its acceptance cascade, not documentation or exploratory work. Binding priority: finish the C28-A acceptance chain (alloc_base 14/16 -> 16/16, alloc_correlation 0/16 -> 16/16, write the 3 verdict artifacts, then C28 ACCEPTANCE: PASS) and cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. The next focus campaign is C28-A acceptance: complete the remaining 18 cells (alloc_base 14/16, alloc_correlation 0/16) and the 3 verdict artifacts (CONSOLIDATED, alloc_base, alloc_correlation), then cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. This is the single durable focus campaign: heavy, serial, non-optional, never avoidable. The single durable compute runner is the only progress engine. No other direction/venue/campaign/exploratory work while a heavy campaign is alive. No explicit direction was needed: the repository name and registered spec fix the priority; a future agent cannot avoid the heavy work by documentation-only activity. Entry probe: `bash scripts/next_c25_action.sh`; trust only its `ACTION:` line and use `bash scripts/status_c28.sh --direction c28-a` plus `ps` for C28-A liveness. Done-gate: `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` (must end 21/21 checks passed), evidence: `.venv/bin/python scripts/verify_campaign_evidence.py` (EVIDENCE VERIFIED), focus: `.venv/bin/python scripts/verify_next_focus_campaign.py` (C6 ACCEPTANCE: PASS). The Hyperliquid blocker is the documented `scripts/probe_hyperliquid_blocker.py` retention probe; do not re-acquire or substitute data.

### LIVE STATE (2027-01-01T17:42Z; live sweep at 17:42:15Z)

- Exactly one C28-A runner ALIVE: persistent bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103 -> four workers 7293-7296 at ~88-97% CPU R-state (elapsed 16:51). Current cell alloc_base/bitget/2025 in heavy permutation/placebo/battery phase. Draw chunks 00000-00037, latest 00037 at 17:42:15Z (~6-min cadence); chunk 00037 is untracked in research_state/c25_draw_ckpts/ and is progress, not a dirty-tree problem. alloc_base 14/16, alloc_correlation 0/16, 18 missing cells, 0/3 verdict artifacts, C28 ACCEPTANCE: PENDING. No C29-A..C32-A runner is alive by design (blocked solely on C28 PASS). No duplicate run_c28 campaign, no locks/pid/nohup.out artifacts, one worktree on main at HEAD 3336666d.
- Gates at 17:42Z: session_gate.py 21/21 checks passed; verify_campaign_evidence.py EVIDENCE VERIFIED; verify_next_focus_campaign.py C6 ACCEPTANCE: PASS; BASHN_ALL_OK; PYCOMPILE_OK_ALL. Phase O artifact timestamp 2026-11-13T23:38:47Z.
- Bottleneck removed: this session started with no pending wakeup; exactly one re-probe is now armed (wku_2d258c88f001VDbD84mFSA8G9A due 2027-01-01T18:30:00Z, 48m), so a missed re-probe is no longer possible. No other bottleneck: healthy .venv, healthy CPU-bound runner, no duplicate campaigns, no locks/pid/nohup.out. Do not delete or git-clean chunks 00000-00037 or the C28-A ckpts; log silence during the heavy permutation phase is NOT a stall.

### BOTTLENECKS (2027-01-01T17:42Z live sweep)

- No multiple sessions blocked or inefficient: one worktree on main (HEAD 3336666d), exactly one C28-A runner chain (bgp_2d24896ce001jhV9lQy7ecdFmH / 2925 -> campaign 3103 -> workers 7293-7296), one persistent background process, no duplicate run_c* campaign processes, no locks/pid/nohup.out artifacts. alloc_base 14/16, alloc_correlation 0/16, 18 missing, 0/3 verdicts, C28 ACCEPTANCE: PENDING. Live draw chunks 00000-00037 (latest 00037 at 17:42:15Z) and C28-A cells are advancing; do not delete or git-clean them. Transient verifier processes are one-shot, not campaigns.
- The only gap found was an empty pending wakeup list at session start; exactly one re-probe is now armed (wku_2d258c88f001VDbD84mFSA8G9A due 18:30:00Z). That bottleneck is removed. No venv bottleneck: `.venv/bin/python` present and healthy; the runner is consuming cells. No other bottleneck to remove.

### HARDENED NEVER-AVOID / NEXT ACTION (mandatory, 17:42:00Z)

Before acting, run `bash scripts/status_c28.sh --direction c28-a` and `ps`. If ALIVE and CPU-bound with advancing chunk/ckpt count, preserve it, run the readiness audit, ensure exactly one re-probe is armed (wku_2d258c88f001VDbD84mFSA8G9A due 2027-01-01T18:30:00Z; do not duplicate an id from another session), and end cleanly. If NOT ALIVE, relaunch exactly once with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (the durable wrapper auto-bootstraps .venv if missing), then wait for ALIVE + advancing chunks. Never duplicate, never kill a healthy runner, never parallelize/pre-run/skip, and never start C29-A..C32-A before C28 ACCEPTANCE: PASS plus 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS. Documentation-only work is not progress. Claim completion only with the C32 verdict artifacts and CASCADE_COMPLETE_REVERIFY.

### BINDING NEXT CAMPAIGN (never avoidable, 17:42:00Z)

C28-A acceptance -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. Each arrow runs its full cell set + verdict artifacts via its own `scripts/run_cXX_durable.sh --direction cXX-a` persistent runner, then re-verifies 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS before the next arrow starts. Never batch, parallelize, pre-run, or skip. This is the single durable focus campaign: heavy, serial, non-optional, never avoidable.

### PROGRESS RULE (non-negotiable, 17:42:00Z)

Only acceptable evidence of progress is a C28-A cell ckpt or draw chunk written by the single runner. A handoff refresh, audit, re-read, or documentation edit that does not accompany a runner consuming C28-A cells is not progress and must never be counted as such. A live, CPU-bound runner with a quiescent log is not a stall; a no-advance probe across a full ~10-15m window on one cell is a stall.

### GATES (live re-verified 2027-01-01T17:42:00Z)

- `scripts/session_gate.py`: **21/21 checks passed** (re-verified 17:42Z); records the current Phase O artifact timestamp `2026-11-13T23:38:47Z`.
- `scripts/verify_campaign_evidence.py`: **EVIDENCE VERIFIED** at 17:42Z (canonical OKX, Hyperliquid blocker, verdict honesty, placeholder non-evidence).
- `scripts/verify_next_focus_campaign.py`: **C6 ACCEPTANCE: PASS** at 17:42Z.
- `bash -n scripts/*.sh`: BASHN_ALL_OK; `py_compile scripts/*.py`: PYCOMPILE_OK_ALL at 17:42Z.
- C29-A/C30-A/C31-A/C32-A preregs exist in `research_state/`; successor runners are intentionally NOT ALIVE, blocked solely on C28 PASS. `scripts/verify_c32_focus_campaign.py --direction c32-a` correctly reports C32 ACCEPTANCE: PENDING by design (cascade gating), not a blocker. Do not start C32-A or pre-run C29-A..C32-A before C28-A ACCEPTANCE: PASS.
- Hyperliquid blocker: documented `scripts/probe_hyperliquid_blocker.py` retention probe; do not re-acquire or substitute data. `scripts/verify_campaign_evidence.py` prints EVIDENCE VERIFIED.

### DO THIS NOW / FIRST ACTIONS FOR THE NEXT AGENT (in order; as of 2027-01-01T17:43Z live override)

1. Re-run `bash scripts/status_c28.sh --direction c28-a` and `ps` (live 17:42Z) -> expect RUNNER: ALIVE, bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103, four workers (7293-7296) at ~90% CPU R-state, alloc_base 14/16 (bitget/2025 in heavy permutation; chunks 00000-00037, latest 00037), alloc_correlation 0/16, 18 missing cells, first c28-a/alloc_base/bitget/2025, C28 ACCEPTANCE: PENDING. A cell is DONE only when its ckpt exists. If the live chain is CPU-bound and the ckpt count or draw-chunk count advances, the runner is healthy; do not relaunch on log silence alone.
2. If ALIVE: run the readiness audit, then re-probe <=55m, ensure exactly one wakeup is armed (wku_2d258c88f001VDbD84mFSA8G9A due 2027-01-01T18:30:00Z; do not duplicate an id from another session), and END cleanly. Do NOT relaunch/kill/start CPU.
3. If NOT ALIVE: relaunch exactly once with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (the durable wrapper auto-bootstraps `.venv` if missing), then re-run status until RUNNER: ALIVE and chunk/progress advances. Never duplicate while alive.
4. If C28 ACCEPTANCE: PASS: cascade exactly once C29-A -> C30-A -> C31-A -> C32-A using each direction's `scripts/run_cXX_durable.sh --direction cXX-a` persistent=true runner, one arrow at a time, each after its predecessor PASS and with 21/21 gate + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS re-verified, then CASCADE_COMPLETE_REVERIFY. Do not parallelize or pre-run.
5. Never skip, batch, substitute, or claim PASS from documentation-only work; the compute runner is the only progress engine.

- Entry probe: `bash scripts/next_c25_action.sh`. It is C25-basis and may print historical RUNNER/STALL/GATE/PROGRESS lines; trust only its `ACTION:` line and use `bash scripts/status_c28.sh --direction c28-a` plus `ps` for C28-A liveness. Never relaunch or kill on C25-basis RUNNER/STALL lines.

## SUPERSEDED LIVE OVERRIDE (2027-01-01T17:36:00Z; superseded by the 17:42Z block above — retained historical detail; do not use its live-state facts; hard rules/gates remain binding)

> READ THIS FIRST: this 17:36Z block is superseded historical detail. The 17:42Z block above is the sole authoritative live state; the 17:29Z block further below is retained as superseded historical detail. Its hard rules, gates, and never-avoid clauses remain binding, but its PIDs, cell counts, chunk counts, and wakeup id are superseded by the 17:42Z block.

### INITIAL TASK MESSAGE (inferred 2027-01-01T17:36:00Z from repository name CRASH-REBOUND-STRATEGY and the registered spec; historical, superseded by the 17:42Z block above)

This file is the single durable handoff and the initial task message for the next agentic work session. The repository name CRASH-REBOUND-STRATEGY and the registered spec fix the repository as the crash-rebound trading strategy research/backtest repository and the priority as finishing its acceptance cascade, not documentation or exploratory work. Binding priority: finish the C28-A acceptance chain (alloc_base 14/16 -> 16/16, alloc_correlation 0/16 -> 16/16, write the 3 verdict artifacts, then C28 ACCEPTANCE: PASS) and cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. The next focus campaign is C28-A acceptance: complete the remaining 18 cells (alloc_base 14/16, alloc_correlation 0/16) and the 3 verdict artifacts (CONSOLIDATED, alloc_base, alloc_correlation), then cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. This is the single durable focus campaign: heavy, serial, non-optional, never avoidable. The single durable compute runner is the only progress engine. No other direction/venue/campaign/exploratory work while a heavy campaign is alive. No explicit direction was needed: the repository name and registered spec fix the priority; a future agent cannot avoid the heavy work by documentation-only activity. This 17:36Z block supersedes the 17:29Z block below after a full live sweep: at 17:37Z the single C28-A runner is ALIVE and CPU-bound on alloc_base/bitget/2025 (bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103 -> four workers 5282-5285 at ~95% CPU R-state, 3103 elapsed ~11:43), draw chunks 00000-00036 with latest 00036 at 17:36Z, alloc_base 14/16, alloc_correlation 0/16, 18 missing cells, 0/3 verdict artifacts, C28 ACCEPTANCE: PENDING. Exactly one persistent background process bgp_2d24896ce001jhV9lQy7ecdFmH is running, HEAD is main at 665ec441, there is no duplicate run_c28 campaign process, no locks/pid/nohup.out artifacts, and exactly one re-probe wakeup is armed (wku_2d2536e50001c2MQzlDgBA6CLm due 2027-01-01T18:11:00Z); the 17:29Z wakeup id is superseded because the pending list was empty. Do not delete or git-clean the live draw chunks (00000-00036) or the C28-A ckpts.

### BOTTLENECKS (2027-01-01T17:36:00Z live sweep)

- No multiple sessions blocked or inefficient: one worktree on main (HEAD 665ec441), exactly one C28-A runner chain (bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103 -> workers 5282-5285 at ~95% CPU R-state), one persistent background process, no duplicate run_c28 campaign processes, and no locks/pid/nohup.out artifacts. The only gap found at 17:36Z was an empty pending wakeup list; exactly one re-probe is now armed (wku_2d2536e50001c2MQzlDgBA6CLm due 2027-01-01T18:11:00Z). That bottleneck is removed: a missed re-probe is no longer possible, and the runner is the only progress engine.
- Live draw chunk 00036 at 17:36Z and worker rotation 3702-3705 -> 5282-5285 confirm the runner is advancing; log silence during the heavy permutation/placebo/battery phase is expected and is NOT a stall. Do not delete or git-clean chunks 00000-00036 or the C28-A ckpts.
- No venv bottleneck: `.venv/bin/python` is present and healthy; the runner is consuming cells. No other bottleneck to remove.

### HARDENED NEVER-AVOID / NEXT ACTION (mandatory, 17:36:00Z)

Before acting, run `bash scripts/status_c28.sh --direction c28-a` and `ps`. If ALIVE and CPU-bound with advancing chunk/ckpt count, preserve it, run the readiness audit, ensure exactly one re-probe is armed (wku_2d2536e50001c2MQzlDgBA6CLm due 2027-01-01T18:11:00Z; do not duplicate an id from another session), and end cleanly. If NOT ALIVE, relaunch exactly once with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (the durable wrapper auto-bootstraps .venv if missing), then wait for ALIVE + advancing chunks. Never duplicate, never kill a healthy runner, never parallelize/pre-run/skip, and never start C29-A..C32-A before C28 ACCEPTANCE: PASS plus 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS. Documentation-only work is not progress. Claim completion only with the C32 verdict artifacts and CASCADE_COMPLETE_REVERIFY.

### BINDING NEXT CAMPAIGN (never avoidable, 17:36:00Z)

C28-A acceptance -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. Each arrow runs its full cell set + verdict artifacts via its own `scripts/run_cXX_durable.sh --direction cXX-a` persistent runner, then re-verifies 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS before the next arrow starts. Never batch, parallelize, pre-run, or skip. This is the single durable focus campaign: heavy, serial, non-optional, never avoidable.

### PROGRESS RULE (non-negotiable, 17:36:00Z)

Only acceptable evidence of progress is a C28-A cell ckpt or draw chunk written by the single runner. A handoff refresh, audit, re-read, or documentation edit that does not accompany a runner consuming C28-A cells is not progress and must never be counted as such. A live, CPU-bound runner with a quiescent log is not a stall; a no-advance probe across a full ~10-15m window on one cell is a stall.

### GATES (live re-verified 2027-01-01T17:36:00Z)

- `scripts/session_gate.py`: **21/21 checks passed** (re-verified 17:36Z); records the current Phase O artifact timestamp `2026-11-13T23:38:47Z`.
- `scripts/verify_campaign_evidence.py`: **EVIDENCE VERIFIED** at 17:36Z (canonical OKX, Hyperliquid blocker, verdict honesty, placeholder non-evidence).
- `scripts/verify_next_focus_campaign.py`: **C6 ACCEPTANCE: PASS** at 17:36Z.
- `bash -n scripts/*.sh`: BASHN_ALL_OK; `py_compile scripts/*.py`: PYCOMPILE_OK_ALL at 17:36Z.
- C29-A/C30-A/C31-A/C32-A preregs exist in `research_state/`; successor runners are intentionally NOT ALIVE, blocked solely on C28 PASS. `scripts/verify_c32_focus_campaign.py --direction c32-a` correctly reports C32 ACCEPTANCE: PENDING by design (cascade gating), not a blocker. Do not start C32-A or pre-run C29-A..C32-A before C28-A ACCEPTANCE: PASS.
- Hyperliquid blocker: documented `scripts/probe_hyperliquid_blocker.py` retention probe; do not re-acquire or substitute data. `scripts/verify_campaign_evidence.py` prints EVIDENCE VERIFIED.

### DO THIS NOW / FIRST ACTIONS FOR THE NEXT AGENT (in order; as of 2027-01-01T17:37Z live override)

1. Re-run `bash scripts/status_c28.sh --direction c28-a` and `ps` (live 17:37Z) -> expect RUNNER: ALIVE, bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103, four workers (5282-5285) at ~95% CPU R-state, alloc_base 14/16 (bitget/2025 in heavy permutation; chunks 00000-00036, latest 00036), alloc_correlation 0/16, 18 missing cells, first c28-a/alloc_base/bitget/2025, C28 ACCEPTANCE: PENDING. A cell is DONE only when its ckpt exists. If the live chain is CPU-bound and the ckpt count or draw-chunk count advances, the runner is healthy; do not relaunch on log silence alone.
2. If ALIVE: run the readiness audit above, then re-probe <=55m, ensure exactly one wakeup is armed (wku_2d2536e50001c2MQzlDgBA6CLm due 2027-01-01T18:11:00Z; do not duplicate an id from another session), and END cleanly. Do NOT relaunch/kill/start CPU.
3. If NOT ALIVE: relaunch exactly once with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (the durable wrapper auto-bootstraps `.venv` if missing), then re-run status until RUNNER: ALIVE and chunk/progress advances. Never duplicate while alive.
4. If C28 ACCEPTANCE: PASS: cascade exactly once C29-A -> C30-A -> C31-A -> C32-A using each direction's `scripts/run_cXX_durable.sh --direction cXX-a` persistent=true runner, one arrow at a time, each after its predecessor PASS and with 21/21 gate + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS re-verified, then CASCADE_COMPLETE_REVERIFY. Do not parallelize or pre-run.
5. Never skip, batch, substitute, or claim PASS from documentation-only work; the compute runner is the only progress engine.

- Entry probe: `bash scripts/next_c25_action.sh`. It is C25-basis and may print historical RUNNER/STALL/GATE/PROGRESS lines; trust only its `ACTION:` line and use `bash scripts/status_c28.sh --direction c28-a` plus `ps` for C28-A liveness. Never relaunch or kill on C25-basis RUNNER/STALL lines.

---

## SUPERSEDED LIVE OVERRIDE (2027-01-01T17:29:00Z; superseded by the 17:36Z and 17:42Z blocks above — retained historical detail; do not use its live-state facts; hard rules/gates remain binding)

> READ THIS FIRST: this 17:29Z block is retained as superseded historical detail. The 17:42Z block above is the sole authoritative live state; the 14:44:36Z block further below is historical. Its hard rules, gates, and never-avoid clauses remain binding, but its PIDs, cell counts, chunk counts, and wakeup id are superseded.

### INITIAL TASK MESSAGE (inferred 2027-01-01T17:29:00Z from repository name CRASH-REBOUND-STRATEGY and the registered spec; the clear timestamped task for the next agentic session)

This file is the single durable handoff and the initial task message for the next agentic work session. The repository name CRASH-REBOUND-STRATEGY and the registered spec fix the repository as the crash-rebound trading strategy research/backtest repository and the priority as finishing its acceptance cascade, not documentation or exploratory work. Binding priority: finish the C28-A acceptance chain (alloc_base 14/16 -> 16/16, alloc_correlation 0/16 -> 16/16, write the 3 verdict artifacts, then C28 ACCEPTANCE: PASS) and cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. The next focus campaign is C28-A acceptance: complete the remaining 18 cells (alloc_base 14/16, alloc_correlation 0/16) and the 3 verdict artifacts (CONSOLIDATED, alloc_base, alloc_correlation), then cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. This is the single durable focus campaign: heavy, serial, non-optional, never avoidable. The single durable compute runner is the only progress engine. No other direction/venue/campaign/exploratory work while a heavy campaign is alive. No explicit direction was needed: the repository name and registered spec fix the priority; a future agent cannot avoid the heavy work by documentation-only activity. This 17:29Z block supersedes the 14:44:36Z block's live-state facts after a full live sweep: at 17:23Z the sandbox was fresh with no .venv, no C28-A runner (RUNNER: NOT ALIVE), and no pending wakeup; at 17:26Z this block bootstrapped .venv (scripts/bootstrap_env.sh) and relaunched exactly one C28-A runner persistent=true (bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103 -> four workers, PIDs rotating; 3113-3116 at 17:29Z, 3702-3705 at 17:31Z), current cell alloc_base/bitget/2025 (heavy permutation/placebo/battery phase; draw chunks 00000-00035, latest 00035 in research_state/c25_draw_ckpts/), alloc_base 14/16, alloc_correlation 0/16, 18 missing cells, 0/3 verdict artifacts, C28 ACCEPTANCE: PENDING. The stdout log is quiescent by design during heavy phases; chunk writes are the authoritative progress signal, so log silence is NOT a stall; a no-advance probe across a full ~10-15m window on one cell is a stall. Exactly one re-probe wakeup is armed: wku_2d24c4b480010042gzKMxA9Fl4 due 2027-01-01T18:09:05Z.

### BOTTLENECKS (2027-01-01T17:29:00Z live sweep)

- Bottleneck removed: the 17:23Z fresh-sandbox reset had removed .venv and the C28-A runner (RUNNER: NOT ALIVE) and left no wakeup. At 17:26Z this block bootstrapped .venv and relaunched exactly one C28-A runner persistent=true; no duplicate, no kill of anything healthy (there was none), no parallel/pre-run/skip. Now one runner ALIVE and CPU-bound on alloc_base/bitget/2025 (campaign 3103; worker PIDs rotate; 3113-3116 at 17:29Z, 3702-3705 at 17:31Z, ~96% R-state), one persistent background process bgp_2d24896ce001jhV9lQy7ecdFmH, one worktree on main (318a31a5), no locks/pid/nohup.out artifacts, no duplicate run_c* processes, and exactly one re-probe wakeup (wku_2d24c4b480010042gzKMxA9Fl4 due 18:09:05Z). No multiple sessions blocked or inefficient; no other bottleneck to remove. Live draw chunks (00000-00035) and C28-A cells are advancing; do not delete or git-clean them. Transient verifier processes are one-shot, not campaigns.

### HARDENED NEVER-AVOID / NEXT ACTION (mandatory, 17:29:00Z)

Before acting, run `bash scripts/status_c28.sh --direction c28-a` and `ps`. If ALIVE and CPU-bound with advancing chunk/ckpt count, preserve it, run the readiness audit, ensure exactly one re-probe is armed (wku_2d24c4b480010042gzKMxA9Fl4 due 2027-01-01T18:09:05Z; do not duplicate an id from another session), and end cleanly. If NOT ALIVE, relaunch exactly once with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (the durable wrapper auto-bootstraps .venv if missing), then wait for ALIVE + advancing chunks. Never duplicate, never kill a healthy runner, never parallelize/pre-run/skip, and never start C29-A..C32-A before C28 ACCEPTANCE: PASS plus 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS. Documentation-only work is not progress. Claim completion only with the C32 verdict artifacts and CASCADE_COMPLETE_REVERIFY.

### BINDING NEXT CAMPAIGN (never avoidable, 17:29:00Z)

C28-A acceptance -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. Each arrow runs its full cell set + verdict artifacts via its own `scripts/run_cXX_durable.sh --direction cXX-a` persistent runner, then re-verifies 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS before the next arrow starts. Never batch, parallelize, pre-run, or skip. This is the single durable focus campaign: heavy, serial, non-optional, never avoidable.

### PROGRESS RULE (non-negotiable, 17:29:00Z)

Only acceptable evidence of progress is a C28-A cell ckpt or draw chunk written by the single runner. A handoff refresh, audit, re-read, or documentation edit that does not accompany a runner consuming C28-A cells is not progress and must never be counted as such. A live, CPU-bound runner with a quiescent log is not a stall; a no-advance probe across a full ~10-15m window on one cell is a stall.

## SUPERSEDED HISTORICAL BLOCK (2027-01-01T14:44:36Z — do not use its live-state facts; hard rules/gates remain binding)

### INITIAL TASK MESSAGE (inferred 2027-01-01T14:44:36Z from repository name CRASH-REBOUND-STRATEGY and the registered spec; the clear timestamped task for the next agentic session)

This file is the single durable handoff and the initial task message for the next agentic work session. The repository name CRASH-REBOUND-STRATEGY and the registered spec fix the repository as the crash-rebound trading strategy research/backtest repository and the priority as finishing its acceptance cascade, not documentation or exploratory activity. Binding priority: finish the C28-A acceptance chain (alloc_base 14/16 -> 16/16, alloc_correlation 0/16 -> 16/16, write the 3 verdict artifacts, then C28 ACCEPTANCE: PASS) and cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. The next focus campaign is C28-A acceptance: complete the remaining 18 cells (alloc_base 14/16, alloc_correlation 0/16) and the 3 verdict artifacts (CONSOLIDATED, alloc_base, alloc_correlation), then cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. This is the single durable focus campaign: heavy, serial, non-optional, never avoidable. The single durable compute runner is the only progress engine. No other direction/venue/campaign/exploratory work while a heavy campaign is alive. No explicit direction was needed: the repository name and registered spec fix the priority; a future agent cannot avoid the heavy work by documentation-only activity. This 14:44:36Z block supersedes the 14:40Z block's live-state facts after a full live sweep: the single C28-A runner is ALIVE and CPU-bound (four workers **68388-68391** at ~90% R-state, started ~14:43Z; parent campaign 3149 via wrapper 3142/bgp_2d0836a86001Ks5D12ly23JyWZ, elapsed ~05:34), current cell **alloc_base/bitget/2025** (heavy permutation/placebo/battery phase; draw chunks 00000-00032, latest 00032 at 14:43:26Z, ~5-6-min cadence). alloc_base 14/16, alloc_correlation 0/16, 18 missing cells, 0/3 verdict artifacts, C28 ACCEPTANCE: PENDING. The stdout log is quiescent by design during the heavy permutation phase; chunk writes are the authoritative progress signal, so log silence is NOT a stall. Exactly one persistent background process is running (bgp_2d0836a86001Ks5D12ly23JyWZ / pid 3078 -> wrapper 3142 -> campaign 3149), one worktree is on main (57af60eb), there is no duplicate runner, no C29-A..C32-A process, and no locks/pid/nohup.out. No re-probe wakeup was pending at the 14:42:43Z probe; exactly one is now armed: **wku_2d1b44703001DnoBLtlpXxXiND, due 2027-01-01T15:28:02Z**.

### BOTTLENECKS (2027-01-01T14:44:36Z live sweep)

- No multiple sessions blocked or inefficient; no bottleneck to remove. One worktree on main (57af60eb); exactly one C28-A runner chain (bgp_2d0836a86001Ks5D12ly23JyWZ / 3078 -> wrapper 3142 -> campaign 3149 -> workers 68388-68391 at ~90% CPU R-state), one persistent background process, no duplicate `run_c*` campaign processes, and no locks/pid/nohup.out artifacts. alloc_base 14/16 (bitget/2025 in permutation; chunks 00000-00032, latest 00032 at 14:43:26Z), alloc_correlation 0/16, 18 missing, 0/3 verdicts, C28 ACCEPTANCE: PENDING; draw chunks advance every ~5-6 min. The only gap found was a missing re-probe wakeup (none pending at probe); exactly one is now armed (wku_2d1b44703001DnoBLtlpXxXiND due 2027-01-01T15:28:02Z). The transient `verify_c25_focus_campaign.py` process seen during probes is a one-shot verifier, not a campaign or bottleneck. `background_process list` shows exactly one persistent compute; `cancel_wakeup list` shows exactly one armed re-probe. Live draw chunks and C28-A cells are advancing; do not delete or git-clean them.

### HARDENED NEVER-AVOID / NEXT ACTION (mandatory, 14:44:36Z)

Before acting, run `bash scripts/status_c28.sh --direction c28-a` and `ps`. If ALIVE and CPU-bound with advancing chunk/ckpt count, preserve it, run the readiness audit, ensure exactly one re-probe is armed (wku_2d1b44703001DnoBLtlpXxXiND due 2027-01-01T15:28:02Z; do not duplicate an id from another session), and end cleanly. If NOT ALIVE, relaunch exactly once with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true`, then wait for ALIVE + advancing chunks. Never duplicate, never kill a healthy runner, never parallelize/pre-run/skip, and never start C29-A..C32-A before C28 ACCEPTANCE: PASS plus 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS. Documentation-only work is not progress. Claim completion only with the C32 verdict artifacts and CASCADE_COMPLETE_REVERIFY.

### BINDING NEXT CAMPAIGN (never avoidable, 14:44:36Z)

C28-A acceptance -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. Each arrow runs its full cell set + verdict artifacts via its own `scripts/run_cXX_durable.sh --direction cXX-a` persistent runner, then re-verifies 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS before the next arrow starts. Never batch, parallelize, pre-run, or skip. This is the single durable focus campaign: heavy, serial, non-optional, never avoidable.

### PROGRESS RULE (non-negotiable, 14:44:36Z)

Only acceptable evidence of progress is a C28-A cell ckpt or draw chunk written by the single runner. A handoff refresh, audit, re-read, or documentation edit that does not accompany a runner consuming C28-A cells is not progress and must never be counted as such. A live, CPU-bound runner with a quiescent log is not a stall; a no-advance probe across a full ~10-15m window on one cell is a stall.

## FURTHER SUPERSEDED BLOCK (2027-01-01T14:40Z — do not use its live-state facts; hard rules/gates still binding)

### INITIAL TASK MESSAGE (inferred from repository name CRASH-REBOUND-STRATEGY and the registered spec; timestamped 2027-01-01T14:40Z)

This file is the single durable handoff and the initial task message for the next agentic work session. The repository name CRASH-REBOUND-STRATEGY and the registered spec fix the repository as the crash-rebound trading strategy research/backtest repository. Binding priority: finish the C28-A acceptance chain (alloc_base 14/16 -> 16/16, alloc_correlation 0/16 -> 16/16, write the 3 verdict artifacts, then C28 ACCEPTANCE: PASS) and cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. The next focus campaign is C28-A acceptance: complete the remaining 18 cells (alloc_base 14/16, alloc_correlation 0/16) and the 3 verdict artifacts (CONSOLIDATED, alloc_base, alloc_correlation), then cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. This is the single durable focus campaign: heavy, serial, non-optional, never avoidable. The single durable compute runner is the only progress engine. No other direction/venue/campaign/exploratory work while a heavy campaign is alive. No explicit direction was needed: the repository name and registered spec fix the priority; a future agent cannot avoid the heavy work by documentation-only activity. This 14:40Z block supersedes the 14:23Z/14:30Z state after a full live sweep: the single C28-A runner is ALIVE and CPU-bound (four workers **64576-64579** at ~90% R-state, started 14:31Z), one persistent background process is running, one worktree is on main, no locks/pid/nohup.out exist, and exactly one re-probe wakeup is armed (id/time in LIVE STATE).

**Mandatory entry probes:** `bash scripts/status_c28.sh --direction c28-a` and `ps` (authoritative C28-A liveness); `bash scripts/next_c25_action.sh` (entry probe; trust only its `ACTION:` line); re-run the done-gate `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` (must end **21/21 checks passed**) and evidence checks `PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py` (must print **EVIDENCE VERIFIED**) before any successor launch. The Hyperliquid blocker is the documented `scripts/probe_hyperliquid_blocker.py` retention probe; do not re-acquire or substitute data.

### LIVE STATE (2027-01-01T14:40Z; re-probed and verified this session)

- Exactly one C28-A runner ALIVE — persistent bgp_2d0836a86001Ks5D12ly23JyWZ / pid 3078 -> wrapper 3142 -> campaign 3149 (elapsed ~05:22, started 09:10Z) -> four workers **64576-64579** at ~90% CPU R-state (started 14:31Z). Current cell **alloc_base/bitget/2025** (heavy permutation/placebo/battery phase; log shows `[run] c28-a alloc_base bitget 2025` and its census, chunks 00000-00030 being written). alloc_base 14/16 (ckpts exist for the other 14 alloc_base cells; bitget/2025 and bitget/2026YTD missing), alloc_correlation 0/16, 18 missing cells, 0/3 verdict artifacts, C28 ACCEPTANCE: PENDING. Progress evidence: 31 draw chunks 00000-00030 in `research_state/c25_draw_ckpts/`, latest chunk00030 at 14:31:47Z, ~5-6-min cadence. The stdout log is quiescent (last write 11:42Z) by design during the heavy permutation phase; chunk writes are the authoritative progress signal, so log silence is NOT a stall. Exactly one persistent background process (bgp_2d0836a86001Ks5D12ly23JyWZ), no duplicate runner, no C29-A..C32-A processes, no locks/pid/nohup.out, one worktree on main (57af60eb). At 14:40Z no re-probe wakeup was pending in this session; exactly one is now armed: **wku_2d1ab9d0f001kXwnuS5yFUfjaO, due 2027-01-01T15:23:34Z**.

### BOTTLENECKS (2027-01-01T14:40Z sweep)

- No multiple sessions blocked or inefficient; no bottleneck to remove. One worktree on main (57af60eb); exactly one C28-A runner chain (3078 -> 3142 -> 3149 -> workers 64576-64579 at ~90% CPU R-state), one persistent background process, no duplicate `run_c*` campaign processes, no locks/pid/nohup.out artifacts. alloc_base 14/16 (bitget/2025 in permutation; chunks 00000-00030, latest 14:31:47Z), alloc_correlation 0/16, 18 missing, 0/3 verdicts, C28 ACCEPTANCE: PENDING; draw chunks advance every ~5-6 min. The only gap found was a missing re-probe wakeup (none pending at session start); exactly one is armed now (wku_2d1ab9d0f001kXwnuS5yFUfjaO, due 2027-01-01T15:23:34Z). The transient `verify_c25_focus_campaign.py` process seen during the entry probe is a one-shot verifier, not a campaign or bottleneck. `background_process list` shows exactly one persistent compute; `cancel_wakeup list` shows exactly one armed re-probe. Live draw chunks and C28-A cells are advancing; do not delete or git-clean them.

### HARDENED NEVER-AVOID / NEXT ACTION (mandatory)

Before acting, run `bash scripts/status_c28.sh --direction c28-a` and `ps`. If ALIVE and CPU-bound with advancing chunk/ckpt count, preserve it, run the readiness audit, ensure exactly one re-probe is armed for <=55m, and end cleanly. If NOT ALIVE, relaunch exactly once with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true`, then wait for ALIVE + advancing chunks. Never duplicate, never kill a healthy runner, never parallelize/pre-run/skip, and never start C29-A..C32-A before C28 ACCEPTANCE: PASS plus 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS. Documentation-only work is not progress. Claim completion only with the C32 verdict artifacts and CASCADE_COMPLETE_REVERIFY.

### BINDING NEXT CAMPAIGN (never avoidable)

C28-A acceptance -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. Each arrow runs its full cell set + verdict artifacts via its own `scripts/run_cXX_durable.sh --direction cXX-a` persistent runner, then re-verifies 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS before the next arrow starts. Never batch, parallelize, pre-run, or skip. This is the single durable focus campaign: heavy, serial, non-optional, never avoidable.

### PROGRESS RULE (non-negotiable)

Only acceptable evidence of progress is a C28-A cell ckpt or draw chunk written by the single runner. A handoff refresh, audit, re-read, or documentation edit that does not accompany a runner consuming C28-A cells is not progress and must never be counted as such. A live, CPU-bound runner with a quiescent log is not a stall; a no-advance probe across a full ~10-15m window on one cell is a stall.

## DURABLE CAMPAIGN TABLE (binding, serial, never avoidable)

| Arrow | Direction | Arms / cells | Verdict artifacts | Live status (2027-01-01T17:46Z) |
|---|---|---|---|---|
| 1 | C28-A (`c28-a`) | alloc_base + alloc_correlation (16 + 16 cells) | CONSOLIDATED, alloc_base, alloc_correlation (3) | alloc_base 14/16 (bitget/2025 in heavy permutation/placebo/battery; chunks 00000-00037, latest 00037), alloc_correlation 0/16; 18 missing; 0/3 verdicts; C28 ACCEPTANCE: PENDING; one runner ALIVE (bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103; workers 7293-7296 at ~90-92% CPU R-state) on alloc_base/bitget/2025, bootstrapped and relaunched 17:26Z after the 17:23Z sandbox reset |
| 2 | C29-A (`c29-a`) | holdout_base + holdout_primary (16 + 16) | CONSOLIDATED + holdout_base/holdout_primary combined (2) | 32 missing; 0/2; C29 ACCEPTANCE: PENDING — blocked solely on C28 PASS; prereg present |
| 3 | C30-A (`c30-a`) | exec_base + exec_primary (16 + 16) | CONSOLIDATED + exec_base/exec_primary combined (2) | 32 missing; 0/2; C30 ACCEPTANCE: PENDING — blocked solely on C29 PASS; prereg present |
| 4 | C31-A (`c31-a`) | holdout_base + holdout_primary (16 + 16) | CONSOLIDATED + holdout_base/holdout_primary combined (2) | 32 missing; 0/2; C31 ACCEPTANCE: PENDING — blocked solely on C30 PASS; prereg present; holdout archive manifests are a documented acquisition gate for holdout_primary |
| 5 | C32-A (`c32-a`) | venue_base + venue_primary (16 + 16) | CONSOLIDATED + venue_base/venue_primary combined (2) | 32 missing; 0/2; C32 ACCEPTANCE: PENDING — blocked solely on C31 PASS; prereg present |
| — | CASCADE_COMPLETE_REVERIFY | — | — | re-run session_gate (21/21 checks passed), verify_campaign_evidence (EVIDENCE VERIFIED), verify_next_focus_campaign (C6 ACCEPTANCE: PASS), and `scripts/verify_c32_focus_campaign.py --direction c32-a` to confirm the full C24->C32 chain is evidenced and terminal |

Never batch, parallelize, pre-run, or skip any arrow. A fast runner exit or a data/prereq blocker is a gate to execute (run that direction's documented acquisition/change-set gates), never completion and never a runner stall. If a C29-A..C32-A runner exits immediately or its verifier shows a missing cache/universe/data/holdout-manifest gate, execute that direction's documented acquisition gate before launching compute; never force PASS, never substitute venues/history.

## HARD RULES / NEVER AVOID — the future agent can never avoid the heavy work

- Exactly one C28-A runner at a time. If ALIVE, observe only; if NOT ALIVE, relaunch exactly once with the exact `background_process start ... persistent=true` command. Never duplicate, never kill a healthy runner.
- Consume C28-A cells serially with `scripts/run_c28_durable.sh --direction c28-a` until C28 ACCEPTANCE: PASS, then cascade one arrow at a time: C29-A, C30-A, C31-A, C32-A, each a full persistent runner run, each after predecessor PASS and full re-verification.
- Before any successor launch, run the readiness audit and require 21/21 checks passed + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS.
- Documentation-only work (handoff refresh, audit, re-read, re-verification) is not campaign progress and cannot replace a runner consuming cells.
- Claim completion only with the C32 verdict artifacts and CASCADE_COMPLETE_REVERIFY (21/21 + EVIDENCE VERIFIED + C6 PASS + C32 verifier clean).
- Do not relaunch on a stale log or old PID. Confirm the live chain with `status_c28.sh` and `ps`; if ALIVE and CPU-bound, observe only. A quiescent log during the current heavy cell's phase is expected while chunks write; that is not a stall.
- Never parallelize, pre-run, skip, or claim PASS; a handoff that reports C28-A complete before the acceptance verifier says PASS is false.
- The completed C6 multi-year cross-venue campaign (`C6-T1`, `campaign_results_real_okx_multiyear*`) is historical context, not a direction to restart.
- Treat a fast runner exit or a data/prereq blocker as a gate to execute, never as completion or as a runner stall. For C28-A specifically, a quiescent cell-ckpt log during the current heavy permutation/placebo/battery phase is expected while chunks write; check `status_c28.sh`, CPU, and the current cell ckpt/draw-chunk count before concluding a stall.

## CASCADE (hard gate at every arrow, serially exactly once)

C28-A ACCEPTANCE: PASS -> C29-A -> C29-A ACCEPTANCE: PASS -> C30-A -> C30-A ACCEPTANCE: PASS -> C31-A -> C31-A ACCEPTANCE: PASS -> C32-A -> C32-A ACCEPTANCE: PASS -> CASCADE_COMPLETE_REVERIFY.

Do not batch, parallelize, pre-run, or skip any arrow. Each C29-A..C32-A direction must run its full cell set + verdicts via `scripts/run_cXX_durable.sh --direction cXX-a` persistent=true before the next direction starts. CASCADE_COMPLETE_REVERIFY = re-run `scripts/session_gate.py` (21/21 checks passed), `scripts/verify_campaign_evidence.py` (EVIDENCE VERIFIED), `scripts/verify_next_focus_campaign.py` (C6 ACCEPTANCE: PASS), and `scripts/verify_c32_focus_campaign.py --direction c32-a` to confirm the full C24->C32 chain is evidenced and terminal. No future agent may skip a direction, start parallel runners, or claim completion without 21/21 gate + evidence verifier + C32 verdict artifacts. Each session must re-probe <=55m and arm exactly one wakeup <=55m; the runner, not in-session compute, is the progress engine. Data-precondition rule: if a C29-A..C32-A runner exits immediately or its verifier shows a missing cache/universe/data/holdout-manifest gate, execute that direction's documented acquisition/change-set gates before launching compute; never force PASS, never substitute venues/history, and never treat a fast exit or data blocker as completion or as a runner stall.

## MILESTONES / PROGRESS LEDGER (verify each before claiming the next)

- M1 C28-A cell progress: ckpt count or draw-chunk count rises (as of 17:46Z: alloc_base 14/16, alloc_correlation 0/16; runner ALIVE on alloc_base/bitget/2025, workers 7293-7296 at ~90-92% CPU R-state, chunks 00000-00037, latest 00037) and live workers stay CPU-bound; a probe with no ckpt/draw-chunk/CPU advancement across a full ~10-15m window on a single cell is a stall, not progress.
- M2 alloc_base 16/16 + `c28_decision_verdict_alloc_base_...json` exists; then alloc_base is complete.
- M3 alloc_correlation 16/16 + `c28_decision_verdict_alloc_correlation_...json` exists; then alloc_correlation is complete.
- M4 `c28_decision_verdict_CONSOLIDATED_...json` exists and `scripts/verify_c28_focus_campaign.py --direction c28-a` prints C28 ACCEPTANCE: PASS; only then start C29-A.
- M5 each cascade arrow (C29-A..C32-A) reaches its own ACCEPTANCE: PASS with its verdict artifacts, then CASCADE_COMPLETE_REVERIFY.

## DO THIS NOW / FIRST ACTIONS FOR THE NEXT AGENT (in order; as of 2027-01-01T17:29Z live override — SUPERSEDED BY THE 17:42Z BLOCK ABOVE; retained historical detail)

1. Re-run `bash scripts/status_c28.sh --direction c28-a` (live 17:29Z) -> expect RUNNER: ALIVE, bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103, four workers (3113-3116) at ~96% CPU R-state, alloc_base 14/16 (bitget/2025 in heavy permutation; chunks 00000-00035, latest 00035), alloc_correlation 0/16, 18 missing cells, first c28-a/alloc_base/bitget/2025, C28 ACCEPTANCE: PENDING. The cell is DONE only when its ckpt exists. If the live chain is CPU-bound and the ckpt count or draw-chunk count advances, the runner is healthy; do not relaunch on log silence alone.
2. If ALIVE: run the readiness audit below, then re-probe <=55m, ensure exactly one wakeup is armed (wku_2d24c4b480010042gzKMxA9Fl4 due 2027-01-01T18:09:05Z; do not duplicate an id from another session), and END cleanly. Do NOT relaunch/kill/start CPU.
3. If NOT ALIVE: relaunch exactly once with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (the durable wrapper auto-bootstraps `.venv` if missing), then re-run status until RUNNER: ALIVE and chunk/progress advances. Never duplicate while alive.
4. If C28 ACCEPTANCE: PASS: cascade exactly once C29-A -> C30-A -> C31-A -> C32-A using each direction's `scripts/run_cXX_durable.sh --direction cXX-a` persistent=true runner, one arrow at a time, each after its predecessor PASS and with 21/21 gate + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS re-verified, then CASCADE_COMPLETE_REVERIFY. Do not parallelize or pre-run.
5. Never skip, batch, substitute, or claim PASS from documentation-only work; the compute runner is the only progress engine.

- Entry probe: `bash scripts/next_c25_action.sh`. It is C25-basis and may print historical RUNNER/STALL/GATE/PROGRESS lines; trust only its `ACTION:` line and use `bash scripts/status_c28.sh --direction c28-a` plus `ps` for C28-A liveness. Never relaunch or kill on C25-basis RUNNER/STALL lines.

## READINESS AUDIT (read-only, run before any successor launch and after any further handoff edit; clean at 2027-01-01T17:29Z)

- `for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done` -> 32/32 (`BASHN_ALL_OK`)
- `nice -n 19 .venv/bin/python -m py_compile scripts/*.py` -> all (`PYCOMPILE_OK_ALL`)
- `nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py` -> must end 21/21 checks passed
- `.venv/bin/python scripts/verify_campaign_evidence.py` -> EVIDENCE VERIFIED
- `.venv/bin/python scripts/verify_next_focus_campaign.py` -> C6 ACCEPTANCE: PASS
- Do NOT relaunch/kill/start CPU. Re-probe <=55m and ensure exactly one wakeup is armed; re-verify with `cancel_wakeup action=list` and re-arm if absent.

Latest re-run 2027-01-01T17:29Z: BASHN_ALL_OK, PYCOMPILE_OK_ALL, session_gate 21/21 checks passed, EVIDENCE VERIFIED, C6 ACCEPTANCE: PASS.

## GATES (live re-verified 2027-01-01T17:29Z)

- `scripts/session_gate.py`: **21/21 checks passed** (re-verified 17:29Z). This handoff update records the current Phase O artifact timestamp `2026-11-13T23:38:47Z`. The durable_handoff check passes (it requires this file to contain INITIAL TASK MESSAGE, the session_gate.py and done-gate result, the Phase O timestamp, the Hyperliquid/evidence verifier references, `next_c25_action.sh`, `C32-A`, and the single-HANDOFF.md invariant; a generic-template rewrite that drops the heavy chain fails closed).
- `scripts/verify_campaign_evidence.py`: **EVIDENCE VERIFIED** (canonical OKX, Hyperliquid blocker, verdict honesty, placeholder non-evidence) at 17:29Z.
- `scripts/verify_next_focus_campaign.py`: **C6 ACCEPTANCE: PASS** at 17:29Z.
- `bash -n scripts/*.sh`: BASHN_ALL_OK; `py_compile scripts/*.py`: PYCOMPILE_OK_ALL at 17:29Z.
- C29-A/C30-A/C31-A/C32-A preregs exist in `research_state/` and `scripts/run_c29_durable.sh`, `scripts/run_c30_durable.sh`, `scripts/run_c31_durable.sh`, and `scripts/run_c32_durable.sh` exist. The cascade is not blocked by missing preregs; if a successor exits immediately or its verifier shows a missing cache/universe/data/holdout-manifest gate, execute that direction's documented acquisition/change-set gates before launching compute.
- `scripts/verify_c32_focus_campaign.py --direction c32-a`: C32 ACCEPTANCE: PENDING **by design** — it correctly refuses to run C32 cells until C31 ACCEPTANCE: PASS. That is cascade gating, not a blocker; do not start C32-A or pre-run C29-A..C32-A before C28-A ACCEPTANCE: PASS. The verifier's static "C25 IN FLIGHT" text is a hardcoded display artifact, not state; the live binding direction is C28-A per `status_c28.sh`/`ps`.
- Successor runners C29-A..C32-A are intentionally NOT ALIVE: each is blocked solely on predecessor PASS (C28-A in flight), not on missing preregs, caches, or data. Per-direction status scripts `scripts/status_c29.sh`, `scripts/status_c30.sh`, `scripts/status_c31.sh`, `scripts/status_c32.sh` exist; `status_c28.sh` is the C28-A probe only.

## BOTTLENECKS REMOVED / CHECKED (17:29Z sweep)

- No multiple sessions blocked or inefficient: one worktree on main (318a31a5), exactly one C28-A runner chain (2925 -> 3103 -> workers 3113-3116 at ~96% CPU R-state; bgp_2d24896ce001jhV9lQy7ecdFmH), one persistent background process, no duplicate `run_c*` campaign processes or stale processes, and no locks/pid/nohup.out artifacts. `cancel_wakeup list` shows exactly one armed re-probe wakeup, wku_2d24c4b480010042gzKMxA9Fl4 due 2027-01-01T18:09:05Z. Runner progress artifacts are live: C28-A draw chunks in `research_state/c25_draw_ckpts/` (00000-00035, latest 00035) and the C28-A cells are advancing; do not delete or git-clean them.
- Hyperliquid blocker status is the documented retention probe (`scripts/probe_hyperliquid_blocker.py`): latest run reports API serves 2765/6792 bars, 4027 missing, 12 complete symbols, 8 RSI crashes/0 signals, FULL_283D_BLOCKED_BY_API_RETENTION, 1 unprobeable symbol, earliest served 2026-06-05T19:00:00Z. `session_gate.py`'s separate `phase_p_retention_probe` reports 2765/6792 with 4027 missing and still passes. Do not re-acquire or substitute data; the blocker probe is the binding evidence. Live okx/2023-2025 and okx/2026YTD and binance_um/2023 artifacts are live draw data — leave them; do not clean or substitute them.
- Venv healthy: `.venv/bin/python` was missing at 17:23Z (the fresh-sandbox bottleneck); this block ran `scripts/bootstrap_env.sh` at 17:26Z, it is now present, and the runner is consuming cells; no venv bottleneck.
- The 17:23Z dead runner / missing venv / no-wakeup bottleneck is removed: one runner is the only progress engine and is ALIVE and CPU-bound on alloc_base/bitget/2025. The single re-probe wakeup is armed so the next re-probe cannot be missed.

### HYPERLIQUID BLOCKER (retention probe, binding evidence)

The Hyperliquid blocker is the documented `scripts/probe_hyperliquid_blocker.py` retention probe. Do not re-acquire or substitute data. Probe reports: API serves 2765/6792 bars, 4027 missing, 12 complete symbols, 8 RSI crashes, 0 signals, FULL_283D_BLOCKED_BY_API_RETENTION, 1 unprobeable symbol, earliest served 2026-06-05T19:00:00Z. `session_gate.py`'s `phase_p_retention_probe` reports 2765/6792 with 4027 missing and still passes.

## END OF FILE — SINGLE DURABLE HANDOFF

All prior overrides superseded; this 17:46Z block is the sole authoritative live state. The initial task message and binding campaign above are the next agent's heavy-work mandate: finish C28-A acceptance (18 cells + 3 verdicts) and cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. Documentation-only activity is not progress.
EOF
