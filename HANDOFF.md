# CRASH-REBOUND-STRATEGY — DURABLE HANDOFF

## INITIAL TASK MESSAGE — inferred 2027-01-01T22:38Z, refreshed 2027-01-01T22:43Z from repository name CRASH-REBOUND-STRATEGY and the registered spec

This is THE clear, timestamped initial task for the next agentic work session and is authoritative for live-state facts. Everything older than the 22:38Z binding block is historical archive and must not override it. The 22:43Z source-fix verification below is current and must not be overridden. The 22:34Z operational block remains the detailed plan, but its live-state facts are superseded by the 22:38Z snapshot below.

### CURRENT LIVE SNAPSHOT — 2027-01-01T22:38Z

- One healthy C28-A runner: ALIVE, chain 2925 -> 3103, parent elapsed ~05:13Z, workers 61172-61175 at ~R-state ~86% CPU (heavy permutation, not stalled).
- alloc_base 16/16. alloc_correlation 1/16 (okx/2023 ckpt 21:55Z); okx/2024 IN PROGRESS, latest draw chunk chunk00004 written 22:32:07Z; next chunk due ~22:39-22:40Z on the observed 7-8m cadence; absence at 22:38Z is NOT a stall. Chunk/ckpt advancement is authoritative; log silence is not.
- C28 gate FAIL: FIX_C28_INTEGRITY (okx/2023 alloc_correlation gross_cap_pct=100.0 != 120.0). 15 alloc_correlation cells missing. Verdicts 1/3: alloc_base present but stale pre-fix PATH_ANCHOR_MISMATCH token; alloc_correlation + CONSOLIDATED missing. C28 ACCEPTANCE: FAIL (integrity fix required before progress).
- Bottlenecks: none removable without killing the healthy runner. Exactly one C28 runner chain and one persistent bg process; no duplicates. Source FIX_C28_INTEGRITY is applied and committed (gross_cap_pct=120.0). The fixed --resume now force-recomputes any alloc_correlation ckpt with gross_cap_pct != 120.0 in place (verified: stale okx/2023 ckpt 100.0 triggers recompute; alloc_base untouched), so the post-exit resume cannot silently reuse 100.0 cells. Full suite 1159 passed/1 skipped after the fix. The live runner predates the fix and wrote 100.0 ckpts — do not relabel. No cron tasks or pending wakeups.
- Gates re-verified 22:38Z: session_gate 21/21, verify_campaign_evidence EVIDENCE VERIFIED, verify_next_focus_campaign C6 ACCEPTANCE: PASS, C28 unit tests 9/9, full pytest 1159 passed/1 skipped. verify_c32_focus_campaign --direction c32-a is PENDING by design (cascade gating), not a blocker.

### SOURCE FIX / VERIFICATION — 2027-01-01T22:43Z

- `scripts/run_c28_campaign.py`: added `_ckpt_gross_cap`/`_needs_recompute`; `--resume` now detects and force-recomputes any alloc_correlation ckpt with gross_cap_pct != 120.0 and overwrites it in place (no deletion). Verified: stale okx/2023 ckpt 100.0 -> recompute=True; alloc_base -> recompute=False. py_compile OK; C28 tests 9/9; full pytest 1159 passed/1 skipped.
- Working tree: HANDOFF.md + run_c28_campaign.py are uncommitted. Preserve them; do not revert or git-clean. The live runner still runs pre-fix code in memory; it must exit before the fixed --resume runs.

1. Preserve the one healthy C28-A compute runner. At 2027-01-01T22:38Z (22:34Z facts unchanged): RUNNER ALIVE and HEALTHY. Persistent chain 2925 -> 3103 (parent elapsed ~05:13Z) -> workers 61172-61175 at ~R-state, ~86% CPU. alloc_base 16/16. alloc_correlation 1/16 (okx/2023 ckpt written 21:55Z); okx/2024 is IN PROGRESS and advancing: research_state/c25_draw_ckpts/..._okx_2024_..._chunk00004.json written 22:32:07Z after chunk00003 at 22:25:00Z (log silence during heavy permutation is NOT a stall; chunk/ckpt advancement is authoritative). Gate FAILS on signal-path drift: gross_cap_pct=100.0 != 120.0 in c28_ckpt_c28-a_alloc_correlation_okx_2023_20261121T013400Z.json (FIX_C28_INTEGRITY). 15 missing alloc_correlation cells. 1/3 verdict artifacts: alloc_base present but stale pre-fix PATH_ANCHOR_MISMATCH token; alloc_correlation + CONSOLIDATED missing. C28 ACCEPTANCE: FAIL (integrity fix required before progress). The fixed --resume will auto-recompute the stale alloc_correlation ckpts (see 3c).
2. Do NOT kill, relaunch, or start a second C28 runner while the live chain is CPU-bound and alloc_correlation draw-chunk count advances. Log silence during heavy permutation is NOT a stall; chunk/ckpt advancement is authoritative. A no-advance probe across a full ~10-15m window on one cell is a stall.
3. When the runner exits (or if NOT ALIVE), launch exactly one fixed runner with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (fixed code, --resume; auto-bootstraps .venv), then wait for ALIVE + advancing alloc_correlation ckpt/draw-chunk count. Never run two C28 runners. FIX_C28_INTEGRITY is fixed in the source: scripts/run_c28_campaign.py alloc_correlation gross_cap_pct is 120.0 (was 100.0; matches the prereg and the gate). The live runner predates that fix and wrote 100.0 alloc_correlation ckpts, so the fixed --resume now detects and force-recomputes every alloc_correlation ckpt whose gross_cap_pct != 120.0 and overwrites those ckpts in place (no deletion, no relabeling); alloc_base is untouched. It then regenerates alloc_correlation + CONSOLIDATED verdicts and rewrites the stale alloc_base PATH_ANCHOR_MISMATCH token using the C26 path_base anchor. Then run the C28 gate; require C28 ACCEPTANCE: PASS. If the gate shows FAIL with PATH_ANCHOR_MISMATCH/stale tokens immediately after exit, that is the stale pre-fix label: run the fixed --resume once before concluding. A 100.0 alloc_correlation ckpt is a FAIL, never PASS.
4. If C28 ACCEPTANCE: PASS, cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY, one arrow at a time, each after predecessor PASS and with 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS re-verified. Each successor full 32-cell run + 2 arm verdicts + CONSOLIDATED via its own `scripts/run_cXX_durable.sh --direction cXX-a persistent=true` runner. Never batch, parallelize, pre-run, or skip. Do not start C29-A..C32-A before C28 ACCEPTANCE: PASS.
5. Never skip, batch, substitute, or claim PASS from documentation-only work. The compute runner is the only progress engine. A fast runner exit or data/prereq blocker is a gate to execute, never completion and never a runner stall.

### NEXT FOCUS CAMPAIGN (never avoidable, 2027-01-01T22:38Z; heavy, serial, non-optional)

1. C28-A remainder (2027-01-01T22:38Z; heavy, serial, non-optional):
   a. Preserve the healthy runner until exit; do NOT kill, relaunch, or duplicate it. At 22:38Z the latest draw chunk is chunk00004 (22:32:07Z); chunk00005 is expected ~22:39-22:40Z. Watch ckpt/draw-chunk advancement, not log silence.
   b. The source FIX_C28_INTEGRITY is applied (alloc_correlation gross_cap_pct 120.0; the fixed --resume auto-recomputes any stale 100.0 alloc_correlation ckpt; 9/9 C28 tests and the full suite 1159 passed/1 skipped pass, py_compile OK). The live runner used 100.0 for alloc_correlation; do not relabel its ckpts.
   c. After exit: launch exactly one fixed --resume C28-A runner. The fixed source now auto-force-recomputes every alloc_correlation ckpt with gross_cap_pct != 120.0 and overwrites those ckpts in place (no deletion; verified against the stale okx/2023 100.0 ckpt while alloc_base is untouched), then regenerates alloc_correlation + CONSOLIDATED verdicts and rewrites the stale alloc_base PATH_ANCHOR_MISMATCH token using the C26 path_base anchor. If a future runner change ever skips 100.0 ckpts, force-recompute each of the 16 alloc_correlation cells before the gate.
   d. Wait for alloc_correlation 16/16 and all 3 verdict artifacts; run the C28 gate and require PASS. If NOT ALIVE, launch that fixed runner directly; never duplicate while alive.
2. C29-A: full 32 cells + 3 verdicts via scripts/run_c29_durable.sh --direction c29-a persistent=true; require PASS + gates.
3. C30-A: full 32 cells + 3 verdicts via scripts/run_c30_durable.sh --direction c30-a persistent=true; require PASS + gates.
4. C31-A: full 32 cells + 3 verdicts via scripts/run_c31_durable.sh --direction c31-a persistent=true; require PASS + gates; honor documented holdout-manifest acquisition gate if runner exits on missing manifest.
5. C32-A: full 32 cells + 3 verdicts via scripts/run_c32_durable.sh --direction c32-a persistent=true; require PASS + gates.
6. CASCADE_COMPLETE_REVERIFY: re-run session_gate (21/21), verify_campaign_evidence (EVIDENCE VERIFIED), verify_next_focus_campaign (C6 ACCEPTANCE: PASS), and verify_c32_focus_campaign.py --direction c32-a clean.

Never batch, parallelize, pre-run, or skip any arrow. A fast runner exit or data/prereq blocker is a gate to execute, never completion and never a runner stall.

### NON-NEGOTIABLE DELIVERABLES (heavy; docs-only work cannot substitute)

- C28-A: alloc_correlation 16/16 ckpts all at gross_cap_pct=120.0; alloc_correlation + CONSOLIDATED verdicts present; stale alloc_base PATH_ANCHOR_MISMATCH token rewritten; C28 ACCEPTANCE: PASS.
- Cascade: C29-A, C30-A, C31-A, C32-A each a full 32-cell run + 2 arm verdicts + CONSOLIDATED with ACCEPTANCE: PASS, after the predecessor PASS and full re-verification.
- CASCADE_COMPLETE_REVERIFY: session_gate 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS + verify_c32_focus_campaign --direction c32-a clean.
- A session that only edits HANDOFF.md/docs, or runs without advancing C28-A chunk/ckpt counts, has made zero campaign progress.

### LIVE STATE / BOTTLENECKS (2027-01-01T22:38Z)

- Live (2027-01-01T22:38Z): one C28-A runner ALIVE and HEALTHY (chain 2925 -> 3103; workers 61172-61175 at ~R-state, ~86% CPU, parent elapsed ~05:13Z). alloc_base 16/16. alloc_correlation 1/16 (okx/2023 ckpt 21:55Z); okx/2024 in progress, latest draw chunk00004 written 22:32:07Z (next expected ~22:39-22:40Z) — advancing, not stalled. Gate FAILS FIX_C28_INTEGRITY (okx/2023 alloc_correlation gross_cap_pct 100.0 != 120.0). 15 missing alloc_correlation cells. 1/3 verdicts: alloc_base present but stale pre-fix PATH_ANCHOR_MISMATCH token; alloc_correlation + CONSOLIDATED missing. C28 ACCEPTANCE: FAIL (FIX_C28_INTEGRITY).
- Bottlenecks: none removable without killing the healthy runner. Removed: run_c28_campaign.py --resume now auto-recomputes stale alloc_correlation ckpts (verified 100.0 -> recompute, alloc_base untouched); full suite 1159 passed/1 skipped, py_compile OK. Single runner chain, one persistent bg process, one worktree on main, no duplicate run_c* processes, healthy .venv. Source FIX_C28_INTEGRITY applied and committed (120.0) but the live runner predates it; no ckpt relabel. Working tree has uncommitted HANDOFF.md + run_c28_campaign.py fixes; preserve them (do not revert/clean). No cron tasks; no pending wakeup. Do not delete or git-clean draw chunks or C28-A ckpts. Log silence during heavy permutation is NOT a stall; chunk/ckpt advancement authoritative.
- Gates re-verified at 22:38Z: session_gate 21/21 checks passed, verify_campaign_evidence EVIDENCE VERIFIED, verify_next_focus_campaign C6 ACCEPTANCE: PASS, bash -n BASHN_ALL_OK, py_compile PYCOMPILE_OK_ALL, C28 unit tests 9/9 passed, full pytest 1159 passed/1 skipped. C28 gate FAILS on FIX_C28_INTEGRITY. verify_c32_focus_campaign --direction c32-a PENDING by design (cascade gating), not a blocker.

### HARD RULES / NEVER AVOID

- Exactly one C28-A runner at a time. If ALIVE, observe only; if NOT ALIVE, relaunch exactly once with exact background_process start ... persistent=true command. Never duplicate, never kill a healthy runner.
- Consume C28-A cells serially until C28 ACCEPTANCE: PASS, then cascade one arrow at a time C29-A, C30-A, C31-A, C32-A, each full persistent runner run, each after predecessor PASS and full re-verification.
- Documentation-only work is not campaign progress and cannot replace a runner consuming cells.
- Claim completion only with C32 verdict artifacts and CASCADE_COMPLETE_REVERIFY.
- Never parallelize, pre-run, skip, or claim PASS.

### CASCADE (hard gate at every arrow, serially exactly once)

C28-A ACCEPTANCE: PASS -> C29-A -> C29-A ACCEPTANCE: PASS -> C30-A -> C30-A ACCEPTANCE: PASS -> C31-A -> C31-A ACCEPTANCE: PASS -> C32-A -> C32-A ACCEPTANCE: PASS -> CASCADE_COMPLETE_REVERIFY.

### ENTRY PROBES AND GATES (run every session)

`bash scripts/next_c25_action.sh`; `bash scripts/status_c28.sh --direction c28-a`; `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` (21-check done-gate); `PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py` (EVIDENCE VERIFIED); `PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py` (C6 ACCEPTANCE). Current gate record (22:38Z): session_gate 21/21 checks passed; verify_campaign_evidence EVIDENCE VERIFIED; verify_next_focus_campaign C6 ACCEPTANCE: PASS. Phase O binding artifact: research_state/episode_edge_okx_full.json generated_at_utc 2026-11-13T23:38:47Z. C6-T1 names the real multi-year OKX campaign artifact research_state/campaign_results_real_okx_multiyear.json (campaign_results_real_okx_multiyear stem). Hyperliquid blocker evidence: scripts/probe_hyperliquid_blocker.py.

### HISTORICAL ARCHIVE (SUPERSEDED — DO NOT USE for live-state facts; hard rules/gates remain binding)

All prior binding blocks, including the 22:34Z live-state facts, are superseded by the 22:38Z binding block above. The 22:34Z operational plan and hard rules remain binding and are retained for audit in git history only. Do not copy their live-state facts, wakeup IDs, worker PIDs, or chunk counts into new work; re-probe live with `bash scripts/status_c28.sh --direction c28-a` and `ps`. The hard rules, never-avoid constraints, gates, and the serial cascade C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY remain binding.

## END OF FILE — SINGLE DURABLE HANDOFF
EOF
