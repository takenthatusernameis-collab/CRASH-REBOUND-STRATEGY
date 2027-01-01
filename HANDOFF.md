# CRASH-REBOUND-STRATEGY — DURABLE HANDOFF

## INITIAL TASK MESSAGE — inferred 2027-01-01T21:33Z from repository name CRASH-REBOUND-STRATEGY and the registered spec

This is THE clear, timestamped initial task for the next agentic work session and is authoritative for live-state facts. Everything below the 21:33Z binding block is historical archive and must not override it.

1. Preserve the one healthy C28-A compute runner. As of 2027-01-01T21:33Z: RUNNER ALIVE and HEALTHY. Persistent chain 2859 -> 2918 -> 2925 -> 3103 (parent elapsed ~04:05Z) -> workers 47490-47493 at ~90% CPU R-state. alloc_base 16/16. alloc_correlation 0/16 but advancing: first cell okx/2023 heavy permutation/placebo/battery, with 39 draw chunks in research_state/c25_draw_ckpts (chunk00038 at 21:30:00Z, ~5 min cadence) toward the 20k permutation floor. 16 missing alloc_correlation cells. 1/3 verdict artifacts: alloc_base present but stale pre-fix PATH_ANCHOR_MISMATCH token; alloc_correlation + CONSOLIDATED missing. C28 ACCEPTANCE: PENDING (16 missing alloc_correlation cells + 2 missing verdicts).
2. Do NOT kill, relaunch, or start a second C28 runner while the live chain is CPU-bound and alloc_correlation draw-chunk count advances. Log silence during heavy permutation is NOT a stall; chunk/ckpt advancement is authoritative. A no-advance probe across a full ~10-15m window on one cell is a stall.
3. When the runner exits (or if NOT ALIVE), launch exactly one fixed runner with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (fixed code, --resume; auto-bootstraps .venv), then wait for ALIVE + advancing alloc_correlation ckpt/draw-chunk count. Never run two C28 runners. The fixed --resume rewrites alloc_correlation + CONSOLIDATED verdicts from ckpts and rewrites the stale alloc_base PATH_ANCHOR_MISMATCH token using the C26 path_base anchor. Then run the C28 gate; require C28 ACCEPTANCE: PASS. If the gate shows FAIL with PATH_ANCHOR_MISMATCH/stale tokens immediately after exit, that is the stale pre-fix label: run the fixed --resume once before concluding.
4. If C28 ACCEPTANCE: PASS, cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY, one arrow at a time, each after predecessor PASS and with 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS re-verified. Each successor full 32-cell run + 2 arm verdicts + CONSOLIDATED via its own `scripts/run_cXX_durable.sh --direction cXX-a persistent=true` runner. Never batch, parallelize, pre-run, or skip. Do not start C29-A..C32-A before C28 ACCEPTANCE: PASS.
5. Never skip, batch, substitute, or claim PASS from documentation-only work. The compute runner is the only progress engine. A fast runner exit or data/prereq blocker is a gate to execute, never completion and never a runner stall.

Entry probe and gates (run every session): `bash scripts/next_c25_action.sh`; `bash scripts/status_c28.sh --direction c28-a`; `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` (21-check done-gate); `PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py` (EVIDENCE VERIFIED); `PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py` (C6 ACCEPTANCE). Current gate record: session_gate 21/21 checks passed; verify_campaign_evidence EVIDENCE VERIFIED; verify_next_focus_campaign C6 ACCEPTANCE: PASS. Phase O binding artifact: research_state/episode_edge_okx_full.json generated_at_utc 2026-11-13T23:38:47Z. C6-T1 names the real multi-year OKX campaign artifact research_state/campaign_results_real_okx_multiyear.json (campaign_results_real_okx_multiyear stem). Hyperliquid blocker evidence: scripts/probe_hyperliquid_blocker.py.

## BINDING TASK MESSAGE (2027-01-01T21:33Z) — supersedes the 21:26Z block

### BINDING INITIAL TASK (2027-01-01T21:33Z)

1. Preserve the one healthy C28-A compute runner. As of 2027-01-01T21:33Z: RUNNER ALIVE and HEALTHY (persistent chain 2859 -> 2918 -> 2925 -> 3103 -> workers 47490-47493 at ~90% CPU R-state, parent elapsed ~04:05Z). alloc_base 16/16. alloc_correlation 0/16 but advancing (first cell okx/2023 heavy permutation/placebo/battery; 39 draw chunks in research_state/c25_draw_ckpts, chunk00038 at 21:30:00Z, ~5 min cadence). 16 missing alloc_correlation cells. 1/3 verdict artifacts (alloc_base present but stale pre-fix PATH_ANCHOR_MISMATCH token); alloc_correlation + CONSOLIDATED missing. C28 ACCEPTANCE: PENDING.
2. Do NOT kill, relaunch, or start a second C28 runner while the live chain is CPU-bound and alloc_correlation draw-chunk count advances. Log silence during heavy permutation is NOT a stall.
3. When the runner exits (or if NOT ALIVE), launch exactly one fixed runner with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (fixed code, --resume; auto-bootstraps .venv), then wait for ALIVE + advancing alloc_correlation ckpt/draw-chunk count. Never run two C28 runners. Fixed --resume rewrites alloc_correlation + CONSOLIDATED verdicts from ckpts and rewrites stale alloc_base PATH_ANCHOR_MISMATCH token using C26 path_base anchor. Then run C28 gate; require C28 ACCEPTANCE: PASS. If gate shows FAIL with PATH_ANCHOR_MISMATCH/stale tokens immediately after exit, that is stale pre-fix label: run fixed --resume once before concluding.
4. If C28 ACCEPTANCE: PASS, cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY, one arrow at a time, each after predecessor PASS and with 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS re-verified. Each successor full 32-cell run + 2 arm verdicts + CONSOLIDATED via its own scripts/run_cXX_durable.sh --direction cXX-a persistent=true runner. Never batch, parallelize, pre-run, or skip. Do not start C29-A..C32-A before C28 ACCEPTANCE: PASS.
5. Never skip, batch, substitute, or claim PASS from documentation-only work. Compute runner is the only progress engine. Live CPU-bound runner with quiescent log is not a stall; no-advance probe across full ~10-15m window on one cell is a stall.

### NEXT FOCUS CAMPAIGN (never avoidable, 2027-01-01T21:33Z; heavy, serial, non-optional)

1. C28-A remainder: preserve healthy runner until exit; then launch exactly one fixed runner with --resume; wait for alloc_correlation 16/16 and all 3 verdict artifacts; run C28 gate and require PASS. If NOT ALIVE, launch that fixed runner directly; never duplicate while alive.
2. C29-A: full 32 cells + 3 verdicts via scripts/run_c29_durable.sh --direction c29-a persistent=true; require PASS + gates.
3. C30-A: full 32 cells + 3 verdicts via scripts/run_c30_durable.sh --direction c30-a persistent=true; require PASS + gates.
4. C31-A: full 32 cells + 3 verdicts via scripts/run_c31_durable.sh --direction c31-a persistent=true; require PASS + gates; honor documented holdout-manifest acquisition gate if runner exits on missing manifest.
5. C32-A: full 32 cells + 3 verdicts via scripts/run_c32_durable.sh --direction c32-a persistent=true; require PASS + gates.
6. CASCADE_COMPLETE_REVERIFY: re-run session_gate (21/21), verify_campaign_evidence (EVIDENCE VERIFIED), verify_next_focus_campaign (C6 ACCEPTANCE: PASS), and verify_c32_focus_campaign.py --direction c32-a clean.

Never batch, parallelize, pre-run, or skip any arrow. A fast runner exit or data/prereq blocker is a gate to execute, never completion and never a runner stall.

### LIVE STATE / BOTTLENECKS (2027-01-01T21:33Z)

- Live (2027-01-01T21:33Z): one C28-A runner ALIVE and HEALTHY (chain 2859 -> 2918 -> 2925 -> 3103 -> workers 47490-47493 at ~90% CPU R-state, parent elapsed ~04:05Z). alloc_base 16/16. alloc_correlation 0/16 but advancing: first cell okx/2023 heavy permutation; 39 draw chunks in research_state/c25_draw_ckpts, chunk00038 at 21:30:00Z, ~5 min cadence. 16 missing alloc_correlation cells. 1/3 verdicts: alloc_base present but stale pre-fix PATH_ANCHOR_MISMATCH token; alloc_correlation + CONSOLIDATED missing. C28 ACCEPTANCE: PENDING.
- Bottlenecks: none removable without killing the healthy runner. Single runner chain, one persistent bg process (bgp_2d24896ce001jhV9lQy7ecdFmH), one worktree on main, no duplicate run_c* processes, healthy .venv. One continuation wakeup armed (wku_2d32ba820001E4GVuYkGqo1u3W, due 2027-01-01T21:43:03Z); no cron tasks. Do not delete or git-clean draw chunks or C28-A ckpts. Log silence during heavy permutation is NOT a stall; chunk/ckpt advancement authoritative.
- Gates re-verified: session_gate 21/21 checks passed, verify_campaign_evidence EVIDENCE VERIFIED, verify_next_focus_campaign C6 ACCEPTANCE: PASS, bash -n BASHN_ALL_OK, py_compile PYCOMPILE_OK_ALL. C28 gate correctly PENDING (16 missing alloc_correlation cells + 2 missing verdicts). verify_c32_focus_campaign --direction c32-a PENDING by design (cascade gating), not a blocker.

### HARD RULES / NEVER AVOID

- Exactly one C28-A runner at a time. If ALIVE, observe only; if NOT ALIVE, relaunch exactly once with exact background_process start ... persistent=true command. Never duplicate, never kill a healthy runner.
- Consume C28-A cells serially until C28 ACCEPTANCE: PASS, then cascade one arrow at a time C29-A, C30-A, C31-A, C32-A, each full persistent runner run, each after predecessor PASS and full re-verification.
- Documentation-only work is not campaign progress and cannot replace a runner consuming cells.
- Claim completion only with C32 verdict artifacts and CASCADE_COMPLETE_REVERIFY.
- Never parallelize, pre-run, skip, or claim PASS.

### CASCADE (hard gate at every arrow, serially exactly once)

C28-A ACCEPTANCE: PASS -> C29-A -> C29-A ACCEPTANCE: PASS -> C30-A -> C30-A ACCEPTANCE: PASS -> C31-A -> C31-A ACCEPTANCE: PASS -> C32-A -> C32-A ACCEPTANCE: PASS -> CASCADE_COMPLETE_REVERIFY.

---

### HISTORICAL ARCHIVE (SUPERSEDED — DO NOT USE for live-state facts; hard rules/gates remain binding)

All prior 21:33Z-and-earlier binding blocks are superseded by the 21:33Z binding block above. The 21:26Z block and everything before it are retained for audit in git history only. Do not copy their live-state facts, wakeup IDs, worker PIDs, or chunk counts into new work; re-probe live with `bash scripts/status_c28.sh --direction c28-a` and `ps`. The hard rules, never-avoid constraints, gates, and the serial cascade C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY remain binding.

## END OF FILE — SINGLE DURABLE HANDOFF
EOF
