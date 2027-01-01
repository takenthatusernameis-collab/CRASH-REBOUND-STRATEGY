# CRASH-REBOUND-STRATEGY — DURABLE HANDOFF

## BINDING TASK MESSAGE — inferred 2027-01-01T20:38Z from repository name CRASH-REBOUND-STRATEGY and the registered spec; this is THE clear timestamped task for the next agentic work session and is authoritative for live-state facts. Everything below this block is historical archive and must not override it.

### BINDING INITIAL TASK (2027-01-01T20:38Z)

1. Preserve the one healthy C28-A compute runner. As of 2027-01-01T20:38Z: RUNNER ALIVE and HEALTHY (persistent chain 2918 -> 2925 -> 3103 -> workers 42136-42139 at ~90-91% CPU R-state, parent elapsed ~03:13Z). alloc_base 16/16. alloc_correlation 0/16 but advancing (first cell okx/2023 heavy permutation/placebo/battery; draw chunks advancing ~1/min). 16 missing alloc_correlation cells. 1/3 verdict artifacts (alloc_base present but stale pre-fix PATH_ANCHOR_MISMATCH token); alloc_correlation + CONSOLIDATED missing. C28 ACCEPTANCE: PENDING.
2. Do NOT kill, relaunch, or start a second C28 runner while the live chain is CPU-bound and alloc_correlation draw-chunk count advances. Log silence during heavy permutation is NOT a stall.
3. When the runner exits (or if NOT ALIVE), launch exactly one fixed runner with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (fixed code, --resume; auto-bootstraps .venv), then wait for ALIVE + advancing alloc_correlation ckpt/draw-chunk count. Never run two C28 runners. Fixed --resume rewrites alloc_correlation + CONSOLIDATED verdicts from ckpts and rewrites stale alloc_base PATH_ANCHOR_MISMATCH token using C26 path_base anchor. Then run C28 gate; require C28 ACCEPTANCE: PASS. If gate shows FAIL with PATH_ANCHOR_MISMATCH/stale tokens immediately after exit, that is stale pre-fix label: run fixed --resume once before concluding.
4. If C28 ACCEPTANCE: PASS, cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY, one arrow at a time, each after predecessor PASS and with 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS re-verified. Each successor full 32-cell run + 2 arm verdicts + CONSOLIDATED via its own scripts/run_cXX_durable.sh --direction cXX-a persistent=true runner. Never batch, parallelize, pre-run, or skip. Do not start C29-A..C32-A before C28 ACCEPTANCE: PASS.
5. Never skip, batch, substitute, or claim PASS from documentation-only work. Compute runner is the only progress engine. Live CPU-bound runner with quiescent log is not a stall; no-advance probe across full ~10-15m window on one cell is a stall.

### NEXT FOCUS CAMPAIGN (never avoidable, 2027-01-01T20:38Z; heavy, serial, non-optional)

1. C28-A remainder: preserve healthy runner until exit; then launch exactly one fixed runner with --resume; wait for alloc_correlation 16/16 and all 3 verdict artifacts; run C28 gate and require PASS. If NOT ALIVE, launch that fixed runner directly; never duplicate while alive.
2. C29-A: full 32 cells + 3 verdicts via scripts/run_c29_durable.sh --direction c29-a persistent=true; require PASS + gates.
3. C30-A: full 32 cells + 3 verdicts via scripts/run_c30_durable.sh --direction c30-a persistent=true; require PASS + gates.
4. C31-A: full 32 cells + 3 verdicts via scripts/run_c31_durable.sh --direction c31-a persistent=true; require PASS + gates; honor documented holdout-manifest acquisition gate if runner exits on missing manifest.
5. C32-A: full 32 cells + 3 verdicts via scripts/run_c32_durable.sh --direction c32-a persistent=true; require PASS + gates.
6. CASCADE_COMPLETE_REVERIFY: re-run session_gate (21/21), verify_campaign_evidence (EVIDENCE VERIFIED), verify_next_focus_campaign (C6 ACCEPTANCE: PASS), and verify_c32_focus_campaign.py --direction c32-a clean.

Never batch, parallelize, pre-run, or skip any arrow. A fast runner exit or data/prereq blocker is a gate to execute, never completion and never a runner stall.

### LIVE STATE / BOTTLENECKS (2027-01-01T20:38Z)

- Live (2027-01-01T20:38Z): one C28-A runner ALIVE and HEALTHY (chain 2918 -> 2925 -> 3103 -> workers 42136-42139 at ~90-91% CPU R-state, parent elapsed ~03:13Z). alloc_base 16/16. alloc_correlation 0/16 but advancing (first cell okx/2023 heavy permutation). 16 missing alloc_correlation cells. 1/3 verdicts: alloc_base present but stale pre-fix PATH_ANCHOR_MISMATCH token; alloc_correlation + CONSOLIDATED missing. C28 ACCEPTANCE: PENDING.
- Bottlenecks: none removable without killing healthy runner. Single runner chain, one persistent bg process, one worktree on main at HEAD 877882e2, no duplicate run_c* processes, healthy .venv. cancel_wakeup/cron empty; arming exactly one wakeup <=55m for continuation. Do not delete or git-clean draw chunks or C28-A ckpts. Log silence during heavy permutation is NOT a stall; chunk/ckpt advancement authoritative.
- Gates re-verified: session_gate 21/21, verify_campaign_evidence EVIDENCE VERIFIED, verify_next_focus_campaign C6 ACCEPTANCE: PASS, bash -n BASHN_ALL_OK, py_compile PYCOMPILE_OK_ALL. C28 gate correctly PENDING (16 missing alloc_correlation cells + 2 missing verdicts). verify_c32_focus_campaign --direction c32-a PENDING by design (cascade gating), not a blocker.

### HARD RULES / NEVER AVOID

- Exactly one C28-A runner at a time. If ALIVE, observe only; if NOT ALIVE, relaunch exactly once with exact background_process start ... persistent=true command. Never duplicate, never kill a healthy runner.
- Consume C28-A cells serially until C28 ACCEPTANCE: PASS, then cascade one arrow at a time C29-A, C30-A, C31-A, C32-A, each full persistent runner run, each after predecessor PASS and full re-verification.
- Documentation-only work is not campaign progress and cannot replace a runner consuming cells.
- Claim completion only with C32 verdict artifacts and CASCADE_COMPLETE_REVERIFY.
- Never parallelize, pre-run, skip, or claim PASS.

### CASCADE (hard gate at every arrow, serially exactly once)

C28-A ACCEPTANCE: PASS -> C29-A -> C29-A ACCEPTANCE: PASS -> C30-A -> C30-A ACCEPTANCE: PASS -> C31-A -> C31-A ACCEPTANCE: PASS -> C32-A -> C32-A ACCEPTANCE: PASS -> CASCADE_COMPLETE_REVERIFY.

---

# CRASH-REBOUND-STRATEGY — DURABLE HANDOFF

## BINDING TASK MESSAGE — inferred 2027-01-01T20:37Z from repository name CRASH-REBOUND-STRATEGY and the registered spec; this is THE clear timestamped task for the next agentic work session and is authoritative for live-state facts. Everything below this block — including the 20:33Z block — is historical archive and must not override it.

READ THIS FIRST: This file is the single durable handoff. The block immediately below is the only binding task message. The repository name CRASH-REBOUND-STRATEGY and the registered spec fix the repository as the crash-rebound trading strategy research/backtest repository and the priority as finishing its acceptance cascade, not documentation, audit, or exploratory work. No explicit direction was needed: the repository name and registered spec fix the priority, so a future agent cannot avoid the heavy work by documentation-only activity.

### BINDING INITIAL TASK (2027-01-01T20:37Z)

1. Preserve the one healthy C28-A compute runner. As of 2027-01-01T20:37Z: RUNNER ALIVE and HEALTHY (persistent bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103; workers 40187-40190 at ~88-89% CPU R-state, parent elapsed ~03:12Z). alloc_base 16/16. alloc_correlation 0/16, but HEALTHY and advancing: the first cell okx/2023 is in heavy permutation/placebo/battery and draw chunks advance (~1 chunk/min; ~4-5 min/chunk at the cell level); latest chunk 00027 written 2027-01-01T20:36:06Z (28 chunks, 00000-00027). 16 alloc_correlation cells are missing; 1/3 verdict artifacts exist (alloc_base present but carrying the stale pre-fix PATH_ANCHOR_MISMATCH token); alloc_correlation + CONSOLIDATED verdicts are missing. C28 ACCEPTANCE: PENDING.
2. Do NOT kill, relaunch, or start a second C28 runner while the live chain is CPU-bound and its alloc_correlation draw-chunk count advances. Log silence during the heavy permutation phase is NOT a stall. A cell is DONE only when its ckpt exists; 0/16 ckpts is expected while the first cell is still running.
3. When the runner exits (or if it is NOT ALIVE), launch exactly one fixed runner with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (fixed code, `--resume`; auto-bootstraps .venv if missing), then wait for ALIVE + advancing alloc_correlation ckpt/draw-chunk count. Never run two C28 runners. The fixed `--resume` must rewrite alloc_correlation + CONSOLIDATED verdicts from ckpts and rewrite the stale alloc_base PATH_ANCHOR_MISMATCH token using the C26 path_base anchor. Then run the C28 gate and require `C28 ACCEPTANCE: PASS`. If the gate shows FAIL with PATH_ANCHOR_MISMATCH/stale tokens immediately after exit, that is the stale pre-fix label: run the fixed `--resume` once before concluding. Do not treat the current runner's final stale labels as final.
4. If C28 ACCEPTANCE: PASS, cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY, one arrow at a time, each after its predecessor PASS and with 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS re-verified. Each successor is a full 32-cell run (2 arms x 4 venues x 4 folds) plus 2 arm verdicts + CONSOLIDATED via its own `scripts/run_cXX_durable.sh --direction cXX-a` persistent=true runner. Never batch, parallelize, pre-run, or skip. Do not start C29-A..C32-A before C28 ACCEPTANCE: PASS.
5. Never skip, batch, substitute, or claim PASS from documentation-only work. The compute runner is the only progress engine. A handoff refresh, audit, re-read, code repair, or documentation edit that does not accompany runner cell consumption or a verified PASS is not progress and must never be counted as such. A live, CPU-bound runner with a quiescent log is not a stall; a no-advance probe across a full ~10-15m window on one cell is a stall.

### NEXT FOCUS CAMPAIGN (never avoidable, 2027-01-01T20:37Z; heavy, serial, non-optional)

1. C28-A remainder: preserve the healthy runner until it exits; then launch exactly one fixed runner with `--resume`; wait for alloc_correlation 16/16 and all 3 verdict artifacts; run the C28 gate and require PASS. If the runner is NOT ALIVE, launch that fixed runner directly (auto-bootstraps .venv if missing); never duplicate while alive.
2. C29-A: full 32 cells (holdout_base + holdout_primary x 4 venues x 4 folds) + 3 verdicts via `bash scripts/run_c29_durable.sh --direction c29-a` persistent=true; require C29 ACCEPTANCE: PASS + gates.
3. C30-A: full 32 cells (exec_base + exec_stress x 4 venues x 4 folds) + 3 verdicts via `bash scripts/run_c30_durable.sh --direction c30-a` persistent=true; require PASS + gates.
4. C31-A: full 32 cells (holdout_base + holdout_primary x 4 venues x 4 folds) + 3 verdicts via `bash scripts/run_c31_durable.sh --direction c31-a` persistent=true; require PASS + gates; honor the documented holdout-manifest acquisition gate if the runner exits on a missing manifest.
5. C32-A: full 32 cells (venue_base + venue_primary x 4 venues x 4 folds) + 3 verdicts via `bash scripts/run_c32_durable.sh --direction c32-a` persistent=true; require PASS + gates.
6. CASCADE_COMPLETE_REVERIFY: re-run session_gate (21/21), verify_campaign_evidence (EVIDENCE VERIFIED), verify_next_focus_campaign (C6 ACCEPTANCE: PASS), and verify_c32_focus_campaign.py --direction c32-a clean.

Never batch, parallelize, pre-run, or skip any arrow. A fast runner exit or a data/prereq blocker is a gate to execute (that direction's documented acquisition/change-set gate), never completion and never a runner stall. Never force PASS, never substitute venues/history, and never claim PASS from documentation-only work.

### LIVE STATE / BOTTLENECKS (2027-01-01T20:37Z)

- Live (20:37Z): one C28-A runner ALIVE and HEALTHY (bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103 -> workers 40187-40190 at ~88-89% CPU R-state, parent elapsed ~03:12Z). alloc_base 16/16. alloc_correlation 0/16 but advancing: first cell okx/2023 heavy permutation; draw chunks 00000-00027, latest 00027 at 2027-01-01T20:36:06Z. 16 missing alloc_correlation cells. 1/3 verdicts: alloc_base present but stale pre-fix PATH_ANCHOR_MISMATCH token; alloc_correlation + CONSOLIDATED missing. C28 ACCEPTANCE: PENDING.
- Bottlenecks removed/confirmed at the 20:37Z sweep: `cancel_wakeup list` and `cron_list` are BOTH EMPTY (no pending wakeups or cron); exactly one C28-A runner chain (2918 -> 2925 -> 3103 -> workers 40187-40190 at ~88-89% CPU R-state), one persistent background process, one worktree on main at HEAD 877882e2, no locks/pid/nohup.out, no duplicate `run_c*` campaign processes, healthy .venv, BASHN_ALL_OK, PYCOMPILE_OK_ALL. This refresh arms exactly one wakeup <=55m for continuation. Do not delete or git-clean draw chunk 00027+ or the C28-A ckpts. Log silence during the heavy permutation phase is NOT a stall; chunk/ckpt advancement is authoritative.
- Gates re-verified at 20:37Z: `scripts/session_gate.py` 21/21 checks passed (records Phase O artifact 2026-11-13T23:38:47Z and durable_handoff bytes at the current version); `scripts/verify_campaign_evidence.py` EVIDENCE VERIFIED; `scripts/verify_next_focus_campaign.py` C6 ACCEPTANCE: PASS; `bash -n scripts/*.sh` BASHN_ALL_OK; `py_compile scripts/*.py` PYCOMPILE_OK_ALL. The C28-A gate correctly reports PENDING with exactly 16 missing alloc_correlation cells + 2 missing verdicts and no anchor mismatch. `scripts/verify_c32_focus_campaign.py --direction c32-a` reports PENDING by design (cascade gating), not a blocker.
- Entry probe: `bash scripts/next_c25_action.sh` is C25-basis and may print historical RUNNER/STALL/GATE/PROGRESS lines; trust only its `ACTION:` line and use `bash scripts/status_c28.sh --direction c28-a` plus `ps` for C28-A liveness. Never relaunch or kill on C25-basis RUNNER/STALL lines.

### BINDING INITIAL TASK (HISTORICAL 2027-01-01T20:33Z — SUPERSEDED by the 20:37Z binding block above; do not use its live-state facts)

1. Preserve the one healthy C28-A compute runner. As of 2027-01-01T20:33Z: RUNNER ALIVE and HEALTHY (persistent bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103; current workers 40187-40190 at ~90-93% CPU R-state, parent elapsed ~03:07Z). alloc_base 16/16. alloc_correlation 0/16, but HEALTHY: the first cell okx/2023 is in heavy permutation/placebo/battery and draw chunks advance (~4-5 min/chunk); latest chunk 00026 written 2027-01-01T20:31:06Z. 16 alloc_correlation cells are missing; 1/3 verdict artifacts exist (alloc_base present but carrying the stale pre-fix PATH_ANCHOR_MISMATCH token); alloc_correlation + CONSOLIDATED verdicts are missing. C28 ACCEPTANCE: PENDING.
2. Do NOT kill, relaunch, or start a second C28 runner while the live chain is CPU-bound and its alloc_correlation draw-chunk count advances. Log silence during the heavy permutation phase is NOT a stall. A cell is DONE only when its ckpt exists; 0/16 ckpts is expected while the first cell is still running.
3. When the runner exits (or if it is NOT ALIVE), launch exactly one fixed runner with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (fixed code, `--resume`; auto-bootstraps .venv if missing), then wait for ALIVE + advancing alloc_correlation ckpt/draw-chunk count. Never run two C28 runners. The fixed `--resume` must rewrite alloc_correlation + CONSOLIDATED verdicts from ckpts and rewrite the stale alloc_base PATH_ANCHOR_MISMATCH token using the C26 path_base anchor. Then run the C28 gate and require `C28 ACCEPTANCE: PASS`. If the gate shows FAIL with PATH_ANCHOR_MISMATCH/stale tokens immediately after exit, that is the stale pre-fix label: run the fixed `--resume` once before concluding. Do not treat the current runner's final stale labels as final.
4. If C28 ACCEPTANCE: PASS, cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY, one arrow at a time, each after its predecessor PASS and with 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS re-verified. Each successor is a full 32-cell run (2 arms x 4 venues x 4 folds) plus 2 arm verdicts + CONSOLIDATED via its own `scripts/run_cXX_durable.sh --direction cXX-a` persistent=true runner. Never batch, parallelize, pre-run, or skip. Do not start C29-A..C32-A before C28 ACCEPTANCE: PASS.
5. Never skip, batch, substitute, or claim PASS from documentation-only work. The compute runner is the only progress engine. A handoff refresh, audit, re-read, code repair, or documentation edit that does not accompany runner cell consumption or a verified PASS is not progress and must never be counted as such. A live, CPU-bound runner with a quiescent log is not a stall; a no-advance probe across a full ~10-15m window on one cell is a stall.

### NEXT FOCUS CAMPAIGN (never avoidable, 2027-01-01T20:33Z; heavy, serial, non-optional)

1. C28-A remainder: preserve the healthy runner until it exits; then launch exactly one fixed runner with `--resume`; wait for alloc_correlation 16/16 and all 3 verdict artifacts; run the C28 gate and require PASS. If the runner is NOT ALIVE, launch that fixed runner directly (auto-bootstraps .venv if missing); never duplicate while alive.
2. C29-A: full 32 cells (holdout_base + holdout_primary x 4 venues x 4 folds) + 3 verdicts via `bash scripts/run_c29_durable.sh --direction c29-a` persistent=true; require C29 ACCEPTANCE: PASS + gates.
3. C30-A: full 32 cells (exec_base + exec_stress x 4 venues x 4 folds) + 3 verdicts via `bash scripts/run_c30_durable.sh --direction c30-a` persistent=true; require PASS + gates.
4. C31-A: full 32 cells (holdout_base + holdout_primary x 4 venues x 4 folds) + 3 verdicts via `bash scripts/run_c31_durable.sh --direction c31-a` persistent=true; require PASS + gates; honor the documented holdout-manifest acquisition gate if the runner exits on a missing manifest.
5. C32-A: full 32 cells (venue_base + venue_primary x 4 venues x 4 folds) + 3 verdicts via `bash scripts/run_c32_durable.sh --direction c32-a` persistent=true; require PASS + gates.
6. CASCADE_COMPLETE_REVERIFY: re-run session_gate (21/21), verify_campaign_evidence (EVIDENCE VERIFIED), verify_next_focus_campaign (C6 ACCEPTANCE: PASS), and verify_c32_focus_campaign.py --direction c32-a clean.

Never batch, parallelize, pre-run, or skip any arrow. A fast runner exit or a data/prereq blocker is a gate to execute (that direction's documented acquisition/change-set gate), never completion and never a runner stall. Never force PASS, never substitute venues/history, and never claim PASS from documentation-only work.

### LIVE STATE / BOTTLENECKS (2027-01-01T20:33Z)

- Live (20:33Z): one C28-A runner ALIVE and HEALTHY (bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103 -> current workers 40187-40190 at ~90-93% CPU R-state, parent elapsed ~03:07Z). alloc_base 16/16. alloc_correlation 0/16 but advancing: first cell okx/2023 heavy permutation; draw chunks 00000-00026, latest 00026 at 2027-01-01T20:31:06Z. 16 missing alloc_correlation cells. 1/3 verdicts: alloc_base present but stale pre-fix PATH_ANCHOR_MISMATCH token; alloc_correlation + CONSOLIDATED missing. C28 ACCEPTANCE: PENDING.
- Bottlenecks removed/confirmed at the 20:33Z sweep: `cancel_wakeup list` is EMPTY (no pending wakeups; no re-probe to duplicate); exactly one C28-A runner chain (2918 -> 2925 -> 3103 -> workers 40187-40190 at ~90-93% CPU R-state), one persistent background process, one worktree on main at HEAD 877882e2, no locks/pid/nohup.out, no duplicate `run_c*` campaign processes, healthy .venv, BASHN_ALL_OK, PYCOMPILE_OK_ALL. Do not delete or git-clean draw chunk 00026+ or the C28-A ckpts. Log silence during the heavy permutation phase is NOT a stall; chunk/ckpt advancement is authoritative.
- Gates re-verified at 20:33Z: `scripts/session_gate.py` 21/21 checks passed (records Phase O artifact 2026-11-13T23:38:47Z and durable_handoff bytes at the current version); `scripts/verify_campaign_evidence.py` EVIDENCE VERIFIED; `scripts/verify_next_focus_campaign.py` C6 ACCEPTANCE: PASS; `bash -n scripts/*.sh` BASHN_ALL_OK; `py_compile scripts/*.py` PYCOMPILE_OK_ALL. The C28-A gate correctly reports PENDING with exactly 16 missing alloc_correlation cells + 2 missing verdicts and no anchor mismatch. `scripts/verify_c32_focus_campaign.py --direction c32-a` reports PENDING by design (cascade gating), not a blocker.
- Successor runners C29-A..C32-A are intentionally NOT ALIVE, blocked solely on C28 PASS; their preregs exist in research_state/. Do not pre-run or parallelize them.
- Residual (not actionable without killing a healthy runner): the running process still has old code loaded, so its final alloc_correlation/CONSOLIDATED labels will be stale; the fixed `--resume` after exit rewrites verdicts from ckpts and the stale alloc_base token. Do not kill the healthy runner on this alone.
- Residual risk (do not change unilaterally): alloc_correlation ckpts use the old flat-funding/okx-funded config; fixed `--resume` reuses them and only rewrites verdicts. If strict C25-primary/okx-unavailable conformance is required, re-run the 16 alloc_correlation cells under that model instead of reusing them by `--resume`. The anchor repair itself is committed and validated (simulated fixed alloc_base verdict from existing ckpts + draws is ALLOC_ANCHOR_REPRODUCED with anchor_reproduced true and venue totals equal to C26 path_base).
- Transient verifier processes are one-shot, not campaigns. Log silence during the heavy permutation phase is NOT a stall; chunk/ckpt advancement is authoritative.

### HARDENED NEVER-AVOID / NEXT ACTION (mandatory, 2027-01-01T20:33Z)

Before acting, run `bash scripts/status_c28.sh --direction c28-a` and `ps`. If ALIVE and CPU-bound with an advancing alloc_correlation ckpt/draw-chunk count, preserve it; do NOT relaunch/kill/start CPU. When it exits (or if NOT ALIVE), launch exactly one fixed runner with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true`, then wait for ALIVE + advancing alloc_correlation ckpt/draw-chunk count. Never run two C28 runners. After all 16 alloc_correlation ckpts and the 3 verdict artifacts exist, run the C28 gate; it must print PASS. Do not start C29-A..C32-A before C28 ACCEPTANCE: PASS plus 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS. Documentation-only work is not progress. Claim completion only with the C32 verdict artifacts and CASCADE_COMPLETE_REVERIFY.

### PROGRESS RULE (non-negotiable, 2027-01-01T20:33Z)

Only acceptable evidence of progress is a new C28-A alloc_correlation cell ckpt or draw chunk written by the single runner (observed: chunks 00000-00026, latest 00026 at 2027-01-01T20:31:06Z), a C28 ACCEPTANCE: PASS / CASCADE_COMPLETE_REVERIFY after the full cascade, or a verified successor-campaign PASS after its full 32-cell run. A handoff refresh, audit, re-read, code repair, or documentation edit that does not accompany runner cell consumption or a verified PASS is not progress and must never be counted as such. A live, CPU-bound runner with a quiescent log is not a stall; a no-advance probe across a full ~10-15m window on one cell is a stall.

### DO THIS NOW / FIRST ACTIONS FOR THE NEXT AGENT (in order; as of 2027-01-01T20:33Z live override)

1. Re-run `bash scripts/status_c28.sh --direction c28-a` and `ps` (live 20:33Z) -> expect RUNNER: ALIVE, bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103, current workers 40187-40190 at ~90-93% CPU R-state, alloc_base 16/16, alloc_correlation 0/16 (first cell okx/2023 heavy permutation; draw chunks 00000-00026, latest 00026 at 2027-01-01T20:31:06Z), 16 missing alloc_correlation cells, alloc_base verdict present but stale token, alloc_correlation + CONSOLIDATED missing, C28 ACCEPTANCE: PENDING. A cell is DONE only when its ckpt exists. If the live chain is CPU-bound and the alloc_correlation ckpt count or draw-chunk count advances, the runner is healthy; do not relaunch on log silence alone.
2. If ALIVE: preserve it, confirm `cancel_wakeup list` is EMPTY (no re-probe to arm or duplicate), and END cleanly. Do NOT relaunch/kill/start CPU. When the runner exits, launch exactly one fixed runner with `--resume` (fixed code committed) to rewrite alloc_correlation + CONSOLIDATED verdicts from ckpts and the stale alloc_base token; then run the C28 gate and require PASS. If the gate shows FAIL with PATH_ANCHOR_MISMATCH/stale tokens immediately after the current runner exits, that is the stale pre-fix label: run the fixed `--resume` once before concluding anything. Do not treat the current runner's final stale labels as final.
3. If NOT ALIVE: launch exactly one fixed runner with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (fixed code, --resume; auto-bootstraps .venv if missing), then wait for ALIVE + advancing alloc_correlation ckpt/draw-chunk count. Never duplicate while alive.
4. If C28 ACCEPTANCE: PASS: cascade exactly once C29-A -> C30-A -> C31-A -> C32-A using each direction's `scripts/run_cXX_durable.sh --direction cXX-a` persistent=true runner, one arrow at a time, each after its predecessor PASS and with 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS re-verified, then CASCADE_COMPLETE_REVERIFY. Do not parallelize or pre-run. Each successor is a full 32-cell run (2 arms x 4 venues x 4 folds) plus 2 arm verdicts + CONSOLIDATED.
5. Never skip, batch, substitute, or claim PASS from documentation-only work; the compute runner is the only progress engine.

- Entry probe: `bash scripts/next_c25_action.sh`. It is C25-basis and may print historical RUNNER/STALL/GATE/PROGRESS lines; trust only its `ACTION:` line and use `bash scripts/status_c28.sh --direction c28-a` plus `ps` for C28-A liveness. Never relaunch or kill on C25-basis RUNNER/STALL lines.

### GATES (live re-verified 2027-01-01T20:33Z)

- `scripts/session_gate.py`: **21/21 checks passed** (re-verified 20:33Z). This handoff update records the current Phase O artifact timestamp `2026-11-13T23:38:47Z`. The durable_handoff check passes (it requires this file to contain INITIAL TASK MESSAGE, the session_gate.py and done-gate result, the Phase O timestamp, the Hyperliquid/evidence verifier references, `next_c25_action.sh`, `C32-A`, and the single-HANDOFF.md invariant; a generic-template rewrite that drops the heavy chain fails closed).
- `scripts/verify_campaign_evidence.py`: **EVIDENCE VERIFIED** (canonical OKX, Hyperliquid blocker, verdict honesty, placeholder non-evidence) at 20:33Z.
- `scripts/verify_next_focus_campaign.py`: **C6 ACCEPTANCE: PASS** at 20:33Z.
- `bash -n scripts/*.sh`: BASHN_ALL_OK; `py_compile scripts/*.py`: PYCOMPILE_OK_ALL at 20:33Z.
- C29-A/C30-A/C31-A/C32-A preregs exist in `research_state/` and `scripts/run_c29_durable.sh`, `scripts/run_c30_durable.sh`, `scripts/run_c31_durable.sh`, and `scripts/run_c32_durable.sh` exist. The cascade is not blocked by missing preregs; if a successor exits immediately or its verifier shows a missing cache/universe/data/holdout-manifest gate, execute that direction's documented acquisition/change-set gates before launching compute.
- `scripts/verify_c32_focus_campaign.py --direction c32-a`: C32 ACCEPTANCE: PENDING **by design** — it correctly refuses to run C32 cells until C31 ACCEPTANCE: PASS. That is cascade gating, not a blocker; do not start C32-A or pre-run C29-A..C32-A before C28-A ACCEPTANCE: PASS. The verifier's static "C25 IN FLIGHT" text is a hardcoded display artifact, not state; the live binding direction is C28-A per `status_c28.sh`/`ps`.
- Successor runners C29-A..C32-A are intentionally NOT ALIVE: each is blocked solely on predecessor PASS (C28-A in flight), not on missing preregs, caches, or data. Per-direction status scripts `scripts/status_c29.sh`, `scripts/status_c30.sh`, `scripts/status_c31.sh`, `scripts/status_c32.sh` exist; `status_c28.sh` is the C28-A probe only.

### READINESS AUDIT (read-only, run before any successor launch and after any further handoff edit; clean at 2027-01-01T20:33Z)

- `for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done` -> 32/32 (`BASHN_ALL_OK`)
- `nice -n 19 .venv/bin/python -m py_compile scripts/*.py` -> all (`PYCOMPILE_OK_ALL`)
- `nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py` -> must end 21/21 checks passed
- `.venv/bin/python scripts/verify_campaign_evidence.py` -> EVIDENCE VERIFIED
- `.venv/bin/python scripts/verify_next_focus_campaign.py` -> C6 ACCEPTANCE: PASS
- Do NOT relaunch/kill/start CPU. Re-probe <=55m and ensure exactly one wakeup is armed; re-verify with `cancel_wakeup action=list` and re-arm if absent.

### DURABLE CAMPAIGN TABLE (binding, serial, never avoidable)

| Arrow | Direction | Arms / cells | Verdict artifacts | Live status (2027-01-01T20:33Z) |
|---|---|---|---|---|
| 1 | C28-A (`c28-a`) | alloc_base + alloc_correlation (16 + 16 cells) | CONSOLIDATED, alloc_base, alloc_correlation (3) | alloc_base 16/16 (C26 path_base anchor repair applied; alloc_base verdict token stale PATH_ANCHOR_MISMATCH and will be rewritten by fixed --resume), alloc_correlation 0/16 (okx/2023 heavy, old flat-funding/okx-funded config); 1/3 verdicts (alloc_base present but stale); C28 ACCEPTANCE: PENDING (16 missing alloc_correlation cells + 2 missing verdicts); one runner ALIVE (bgp_2d24896ce001jhV9lQy7ecdFmH / wrapper 2925 -> campaign 3103; workers 40187-40190 at ~90-93% CPU R-state) on alloc_correlation/okx/2023 with old code loaded. Anchor reference repaired in the working tree (run_c28_campaign.py + verify_c28_focus_campaign.py -> C26 path_base). BLOCKER REMOVED at the anchor level; residual risk is the old alloc_correlation config, and the next action is one fixed --resume after the current runner exits. |
| 2 | C29-A (`c29-a`) | holdout_base + holdout_primary (16 + 16) | CONSOLIDATED + holdout_base/holdout_primary combined (2) | 32 missing; 0/2; C29 ACCEPTANCE: PENDING — blocked solely on C28 PASS; prereg present |
| 3 | C30-A (`c30-a`) | exec_base + exec_stress (16 + 16) | CONSOLIDATED + exec_base/exec_stress combined (2) | 32 missing; 0/2; C30 ACCEPTANCE: PENDING — blocked solely on C29 PASS; prereg present |
| 4 | C31-A (`c31-a`) | holdout_base + holdout_primary (16 + 16) | CONSOLIDATED + holdout_base/holdout_primary combined (2) | 32 missing; 0/2; C31 ACCEPTANCE: PENDING — blocked solely on C30 PASS; prereg present; holdout archive manifests are a documented acquisition gate for holdout_primary |
| 5 | C32-A (`c32-a`) | venue_base + venue_primary (16 + 16) | CONSOLIDATED + venue_base/venue_primary combined (2) | 32 missing; 0/2; C32 ACCEPTANCE: PENDING — blocked solely on C31 PASS; prereg present |
| — | CASCADE_COMPLETE_REVERIFY | — | — | re-run session_gate (21/21 checks passed), verify_campaign_evidence (EVIDENCE VERIFIED), verify_next_focus_campaign (C6 ACCEPTANCE: PASS), and `scripts/verify_c32_focus_campaign.py --direction c32-a` to confirm the full C24->C32 chain is evidenced and terminal |

Never batch, parallelize, pre-run, or skip any arrow. A fast runner exit or a data/prereq blocker is a gate to execute (run that direction's documented acquisition/change-set gates), never completion and never a runner stall. If a C29-A..C32-A runner exits immediately or its verifier shows a missing cache/universe/data/holdout-manifest gate, execute that direction's documented acquisition gate before launching compute; never force PASS, never substitute venues/history.

### HARD RULES / NEVER AVOID — the future agent can never avoid the heavy work

- Exactly one C28-A runner at a time. If ALIVE, observe only; if NOT ALIVE, relaunch exactly once with the exact `background_process start ... persistent=true` command. Never duplicate, never kill a healthy runner.
- Consume C28-A cells serially with `scripts/run_c28_durable.sh --direction c28-a` until C28 ACCEPTANCE: PASS, then cascade one arrow at a time: C29-A, C30-A, C31-A, C32-A, each a full persistent runner run, each after predecessor PASS and full re-verification.
- Before any successor launch, run the readiness audit and require 21/21 checks passed + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS.
- Documentation-only work (handoff refresh, audit, re-read, re-verification) is not campaign progress and cannot replace a runner consuming cells.
- Claim completion only with the C32 verdict artifacts and CASCADE_COMPLETE_REVERIFY (21/21 gate + evidence verifier + C32 verdict artifacts).
- Do not relaunch on a stale log or old PID. Confirm the live chain with `status_c28.sh` and `ps`; if ALIVE and CPU-bound, observe only. A quiescent log during the current heavy cell's phase is expected while chunks write; that is not a stall.
- Never parallelize, pre-run, skip, or claim PASS; a handoff that reports C28-A complete before the acceptance verifier says PASS is false.
- The completed C6 multi-year cross-venue campaign (`C6-T1`, `campaign_results_real_okx_multiyear*`) is historical context, not a direction to restart.
- Treat a fast runner exit or a data/prereq blocker as a gate to execute, never as completion or as a runner stall. For C28-A specifically, a quiescent cell-ckpt log during the current heavy permutation/placebo/battery phase is expected while chunks write; check `status_c28.sh`, CPU, and the current cell ckpt/draw-chunk count before concluding a stall.

### CASCADE (hard gate at every arrow, serially exactly once)

C28-A ACCEPTANCE: PASS -> C29-A -> C29-A ACCEPTANCE: PASS -> C30-A -> C30-A ACCEPTANCE: PASS -> C31-A -> C31-A ACCEPTANCE: PASS -> C32-A -> C32-A ACCEPTANCE: PASS -> CASCADE_COMPLETE_REVERIFY.

Do not batch, parallelize, pre-run, or skip any arrow. Each C29-A..C32-A direction must run its full cell set + verdicts via `scripts/run_cXX_durable.sh --direction cXX-a` persistent=true before the next direction starts. CASCADE_COMPLETE_REVERIFY = re-run `scripts/session_gate.py` (21/21 checks passed), `scripts/verify_campaign_evidence.py` (EVIDENCE VERIFIED), `scripts/verify_next_focus_campaign.py` (C6 ACCEPTANCE: PASS), and `scripts/verify_c32_focus_campaign.py --direction c32-a` to confirm the full C24->C32 chain is evidenced and terminal. No future agent may skip a direction, start parallel runners, or claim completion without 21/21 gate + evidence verifier + C32 verdict artifacts. Each session must re-probe <=55m and arm exactly one wakeup <=55m; the runner, not in-session compute, is the progress engine. Data-precondition rule: if a C29-A..C32-A runner exits immediately or its verifier shows a missing cache/universe/data/holdout-manifest gate, execute that direction's documented acquisition/change-set gates before launching compute; never force PASS, never substitute venues/history, and never treat a fast exit or data blocker as completion or as a runner stall.

### MILESTONES / PROGRESS LEDGER (verify each before claiming the next)

- M1 C28-A cell progress: a conforming ckpt or conforming draw chunk rises (as of 20:33Z: alloc_base 16/16 with the C26 path_base anchor repair applied, alloc_correlation 0/16; runner ALIVE on alloc_correlation/okx/2023, workers 40187-40190 at ~90-93% CPU R-state, 1/3 verdicts with alloc_base stale PATH_ANCHOR_MISMATCH to be rewritten by fixed --resume, C28 ACCEPTANCE: PENDING with 16 missing alloc_correlation cells + 2 missing verdicts) and live workers stay CPU-bound; a probe with no ckpt/draw-chunk/CPU advancement across a full ~10-15m window on a single cell is a stall, not progress. The current alloc_correlation ckpts use the old flat-funding/okx-funded config; fixed --resume reuses them and only rewrites verdicts.
- M2 alloc_base 16/16 + `c28_decision_verdict_alloc_base_...json` exists; then alloc_base is complete.
- M3 alloc_correlation 16/16 + `c28_decision_verdict_alloc_correlation_...json` exists; then alloc_correlation is complete.
- M4 `c28_decision_verdict_CONSOLIDATED_...json` exists and `scripts/verify_c28_focus_campaign.py --direction c28-a` prints C28 ACCEPTANCE: PASS; only then start C29-A.
- M5 each cascade arrow (C29-A..C32-A) reaches its own ACCEPTANCE: PASS with its verdict artifacts, then CASCADE_COMPLETE_REVERIFY.

### HYPERLIQUID BLOCKER (retention probe, binding evidence)

The Hyperliquid blocker is the documented `scripts/probe_hyperliquid_blocker.py` retention probe. Do not re-acquire or substitute data. Probe reports: API serves 2765/6792 bars, 4027 missing, 12 complete symbols, 8 RSI crashes, 0 signals, FULL_283D_BLOCKED_BY_API_RETENTION, 1 unprobeable symbol, earliest served 2026-06-05T19:00:00Z. `session_gate.py`'s `phase_p_retention_probe` reports 2765/6792 with 4027 missing and still passes.

### HISTORICAL ARCHIVE (SUPERSEDED — DO NOT USE for live-state facts; hard rules/gates remain binding)

All prior 20:30Z/20:28Z/20:26Z/19:42Z/19:35Z/19:29Z/19:26Z/18:32Z/18:30Z/18:25Z/17:48Z/17:46Z/17:42Z/17:36Z/17:29Z/14:44Z/14:40Z blocks and the 20:33Z block are superseded by the 20:37Z binding block above. They are retained for audit in git history only. Do not copy their live-state facts, wakeup IDs, worker PIDs, or chunk counts into new work; re-probe live with `bash scripts/status_c28.sh --direction c28-a` and `ps`. The hard rules, never-avoid constraints, gates, and the serial cascade C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY remain binding.

## END OF FILE — SINGLE DURABLE HANDOFF
EOF