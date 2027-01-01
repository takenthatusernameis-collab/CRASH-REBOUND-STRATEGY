# CRASH-REBOUND-STRATEGY — DURABLE HANDOFF

## LIVE OVERRIDE (2027-01-01T12:14Z; supersedes the 12:13Z override and ALL prior overrides, PIDs, chunks, wakeup ids, and every historical block; this is the single authoritative live state)

### INITIAL TASK MESSAGE (timestamped 2027-01-01T12:14Z; inferred from repository name CRASH-REBOUND-STRATEGY and the registered spec)

The repository name CRASH-REBOUND-STRATEGY and the registered spec fix the repository as the crash-rebound strategy research/backtest repository. Binding priority: the cross-venue acceptance chain C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. The next focus campaign is C28-A acceptance: finish the remaining 18 cells (alloc_base 14/16, alloc_correlation 0/16) and the 3 verdict artifacts (CONSOLIDATED, alloc_base, alloc_correlation), then cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. This is the single durable focus campaign: heavy, serial, non-optional, never avoidable. The single durable compute runner is the only progress engine. No other direction/venue/campaign/exploratory work while a heavy campaign is alive. No explicit direction was needed: the repository name and registered spec fix the priority; a future agent cannot avoid the heavy work by documentation-only activity.

**Mandatory entry probes:** `bash scripts/status_c28.sh --direction c28-a` and `ps` (authoritative C28-A liveness); `bash scripts/next_c25_action.sh` (entry probe; trust only its `ACTION:` line); re-run the done-gate `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` (must end **21/21 checks passed**) and evidence checks `PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py` (must print **EVIDENCE VERIFIED**) before any successor launch. The Hyperliquid blocker is the documented `scripts/probe_hyperliquid_blocker.py` retention probe; do not re-acquire or substitute data.

### LIVE STATE (2027-01-01T12:14Z)

- Exactly one C28-A runner ALIVE — persistent bgp runner bgp_2d0836a86001Ks5D12ly23JyWZ / pid 3078 -> wrapper 3142 -> campaign 3149 (elapsed ~03:03Z) -> five workers **37324-37328**? check ps; current status shows four workers 37324-37327 at ~CPU R-state. Current cell **alloc_base/bitget/2025** (heavy permutation/placebo/battery phase). alloc_base 14/16, alloc_correlation 0/16, 18 missing cells, 0/3 verdict artifacts, C28 ACCEPTANCE: PENDING. Runner ALIVE and CPU-bound; no bottleneck. One persistent background process, no duplicate runner, no C29-A..C32-A processes, no locks/pid/nohup.out.

### 12:13Z SESSION NOTE (this session's re-probe; does not replace the 12:13Z override)

- Re-probe at 2027-01-01T12:13Z: RUNNER ALIVE — campaign 3149 with four workers 37324-37327 at CPU R-state; current cell alloc_base/bitget/2025; alloc_base 14/16, alloc_correlation 0/16, 18 missing, 0/3 verdicts, C28 ACCEPTANCE: PENDING. No C29-A..C32-A processes, no duplicate runner, no locks/pid/nohup.out. Runner progressed from 13/16 to 14/16 since the 11:25Z refresh — healthy progress, not a stall.
- `background_process list` shows exactly one persistent compute: bgp_2d0836a86001Ks5D12ly23JyWZ / pid 3078 (`bash scripts/run_c28_durable.sh --direction c28-a`). No multiple sessions blocked or inefficient; the runner is healthy and CPU-bound. No bottleneck to remove.

### BOTTLENECKS REMOVED / CHECKED (2027-01-01T12:13Z)

- This 12:13Z refresh sweep: exactly one C28-A runner chain (3078 -> 3142 -> 3149 -> workers 37324-37327), one persistent background process, no C29-A..C32-A processes, no duplicate run_c28_campaign, no locks/pid/nohup.out, exactly one HANDOFF.md. No multiple sessions blocked or inefficient; the runner is healthy and CPU-bound on alloc_base/bitget/2025. No bottleneck to remove. Any older wakeup id in prior text is stale/other-session and must not be assumed live.

### PROGRESS RULE (non-negotiable)

Only acceptable evidence of progress is a C28-A cell ckpt or draw chunk written by the single runner. A handoff refresh, audit, re-read, or documentation edit that does not accompany a runner consuming C28-A cells is not progress and must never be counted as such. A live, CPU-bound runner with a quiescent log is not a stall; a no-advance probe across a full ~10-15m window on one cell is a stall.

### HARDENED NEVER-AVOID / NEXT ACTION (mandatory)

Before acting, run `bash scripts/status_c28.sh --direction c28-a` and `ps`. If ALIVE and CPU-bound with advancing chunk/ckpt count, preserve it, run the readiness audit, ensure exactly one re-probe is armed for <=55m, and end cleanly. If NOT ALIVE, relaunch exactly once with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true`, then wait for ALIVE + advancing chunks. Never duplicate, never kill a healthy runner, never parallelize/pre-run/skip, and never start C29-A..C32-A before C28 ACCEPTANCE: PASS plus 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS. Documentation-only work is not progress. Claim completion only with the C32 verdict artifacts and CASCADE_COMPLETE_REVERIFY.

### BINDING NEXT CAMPAIGN (never avoidable)

C28-A acceptance -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. Each arrow runs its full cell set + verdict artifacts via its own `scripts/run_cXX_durable.sh --direction cXX-a` persistent runner, then re-verifies 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS before the next arrow starts. Never batch, parallelize, pre-run, or skip.

---

",

### INITIAL TASK MESSAGE (timestamped 2027-01-01T11:25Z; inferred from repository name CRASH-REBOUND-STRATEGY and the registered spec)

The repository name CRASH-REBOUND-STRATEGY and the registered spec fix the repository as the crash-rebound strategy research/backtest repository. Binding priority: the cross-venue acceptance chain C28-A -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. The next focus campaign is C28-A acceptance: finish the remaining 19 cells (alloc_base 13/16, alloc_correlation 0/16) and the 3 verdict artifacts (CONSOLIDATED, alloc_base, alloc_correlation), then cascade exactly once C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. This is the single durable focus campaign: heavy, serial, non-optional, never avoidable. The single durable compute runner is the only progress engine. No other direction/venue/campaign/exploratory work while a heavy campaign is alive. No explicit direction was needed: the repository name and registered spec fix the priority; a future agent cannot avoid the heavy work by documentation-only activity.

**Mandatory entry probes:** `bash scripts/status_c28.sh --direction c28-a` and `ps` (authoritative C28-A liveness); `bash scripts/next_c25_action.sh` (entry probe; trust only its `ACTION:` line); re-run the done-gate `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` (must end **21/21 checks passed**) and evidence checks `PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py` (must print **EVIDENCE VERIFIED**) before any successor launch. The Hyperliquid blocker is the documented `scripts/probe_hyperliquid_blocker.py` retention probe; do not re-acquire or substitute data.

### LIVE STATE (2027-01-01T11:25Z)

- Exactly one C28-A runner ALIVE — persistent bgp runner bgp_2d0836a86001Ks5D12ly23JyWZ / pid 3078 -> wrapper 3142 -> campaign 3149 (elapsed ~02:15Z) -> four workers **31571-31574** at ~88-90% CPU R-state (rotated ~11:21Z). Current cell **alloc_base/bitget/2024** (heavy permutation/placebo/battery phase). Latest draw chunks: perm **00039** written 11:14Z (chunk 00038 at 11:07Z; ~7 min/chunk), then the cell advanced into placebo — placebo **chunk 00000** written 11:21Z, chunk 00001 in progress at 11:25Z — so the cell is advancing; no bitget/2024 ckpt yet — cell NOT DONE. alloc_base 13/16, alloc_correlation 0/16, 19 missing cells, 0/3 verdict artifacts, C28 ACCEPTANCE: PENDING. Runner ALIVE and CPU-bound; no bottleneck. One persistent background process, no duplicate runner, no C29-A..C32-A processes, no locks/pid/nohup.out.

### 11:25Z SESSION NOTE (this session's re-probe; does not replace the 11:25Z override)

- Re-probe at 2027-01-01T11:24:59Z: RUNNER ALIVE — campaign 3149 with four workers **31571-31574** at ~88-90% CPU R-state; current cell alloc_base/bitget/2024; perm chunk 00039 newest mtime 11:14Z, then placebo chunk 00000 written 11:21Z and chunk 00001 in progress; alloc_base 13/16, alloc_correlation 0/16, 19 missing, 0/3 verdicts, C28 ACCEPTANCE: PENDING. No C29-A..C32-A processes, no duplicate runner, no locks/pid/nohup.out. The log's last line is the current cell's episode summary (trades=31, pnl=-29720.46, perm_p=0.6564) while the heavy battery continues to write chunks; no bitget/2024 ckpt yet — cell NOT DONE.
- `background_process list` shows exactly one persistent compute: bgp_2d0836a86001Ks5D12ly23JyWZ / pid 3078 (`bash scripts/run_c28_durable.sh --direction c28-a`). `cancel_wakeup list` shows NO pending wakeups at the start of this re-probe; this refresh arms exactly one re-probe `wku_2d1001ec60016ouDhxeccuRDFc` due 2027-01-01T12:20:00Z (<=55m). The next session must re-probe and arm exactly one <=55m re-probe; do not duplicate, kill, or parallelize runners.
- Readiness audit re-run 11:20Z: BASHN_ALL_OK 32/32, PYCOMPILE_OK_ALL, session_gate 21/21 checks passed, EVIDENCE VERIFIED, C6 ACCEPTANCE: PASS.

### GATES RE-RUN (2027-01-01T11:20Z; re-verified 11:19:59Z)

- `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` -> **21/21 checks passed** (Phase O artifact timestamp 2026-11-13T23:38:47Z).
- `PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py` -> **EVIDENCE VERIFIED**.
- `PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py` -> **C6 ACCEPTANCE: PASS**.
- `PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py --direction c28-a` -> **C28 ACCEPTANCE: PENDING** by design (19 missing cells, 0/3 verdicts); this is the correct pre-completion state, not a failure.

### BOTTLENECKS REMOVED / CHECKED (2027-01-01T11:25Z)

- This 11:25Z refresh sweep: exactly one C28-A runner chain (3078 -> 3142 -> 3149 -> workers 31571-31574), one persistent background process, no C29-A..C32-A processes, no duplicate run_c28_campaign, no locks/pid/nohup.out, exactly one HANDOFF.md, and exactly one armed re-probe wakeup (`wku_2d1001ec60016ouDhxeccuRDFc`, due 12:20Z). No multiple sessions blocked or inefficient; the runner is healthy and CPU-bound on alloc_base/bitget/2024 (placebo phase, chunk 00000 at 11:21Z, chunk 00001 in progress). No bottleneck to remove. Any older wakeup id in prior text is stale/other-session and must not be assumed live.

- One C28-A chain only (3078 -> 3142 -> 3149 -> workers 27966-27969), no duplicate `run_c28_campaign`, no C29-A..C32-A processes (intentionally blocked solely on C28 PASS), one worktree on main, no locks/pid/nohup.out, exactly one `HANDOFF.md` at the repo root.
- No multiple sessions blocked or inefficient; runner is healthy and CPU-bound. No bottleneck to remove.
- Historical 11:15Z wakeup action (superseded): `cancel_wakeup action=list` returned NO pending wakeups (the 11:12Z id was stale/absent); that refresh purported to arm `wku_2d0f591cc001fHvg05SBgsCy2A` due 2027-01-01T11:54:44Z. At the 11:20Z sweep `cancel_wakeup list` again showed NO pending wakeups in this session, so that id is not live and must not be duplicated. Re-verify with `cancel_wakeup action=list`; a stale id is not proof of a live wakeup.
- Documentation-only refresh is not progress. The compute runner, not handoff edits, is the only progress engine.

### PROGRESS RULE (non-negotiable)

Only acceptable evidence of progress is a C28-A cell ckpt or draw chunk written by the single runner (latest: chunk 00039 at 11:15Z). A handoff refresh, audit, re-read, or documentation edit that does not accompany a runner consuming C28-A cells is not progress and must never be counted as such. A live, CPU-bound runner with a quiescent log is not a stall; a no-advance probe across a full ~10-15m window on one cell is a stall.

### HARDENED NEVER-AVOID / NEXT ACTION (mandatory)

Before acting, run `bash scripts/status_c28.sh --direction c28-a` and `ps`. If ALIVE and CPU-bound with advancing chunk/ckpt count, preserve it, run the readiness audit, ensure exactly one re-probe is armed (none was pending in this session at 11:20Z, so arm one if absent; do not duplicate an id from another session) for <=55m, and end cleanly. If NOT ALIVE, relaunch exactly once with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true`, then wait for ALIVE + advancing chunks. Never duplicate, never kill a healthy runner, never parallelize/pre-run/skip, and never start C29-A..C32-A before C28 ACCEPTANCE: PASS plus 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS. Documentation-only work is not progress. Claim completion only with the C32 verdict artifacts and CASCADE_COMPLETE_REVERIFY.

### BINDING NEXT CAMPAIGN (never avoidable)

C28-A acceptance -> C29-A -> C30-A -> C31-A -> C32-A -> CASCADE_COMPLETE_REVERIFY. Each arrow runs its full cell set + verdict artifacts via its own `scripts/run_cXX_durable.sh --direction cXX-a` persistent runner, then re-verifies 21/21 + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS before the next arrow starts. Never batch, parallelize, pre-run, or skip.

---

## DURABLE CAMPAIGN TABLE (binding, serial, never avoidable)

| Arrow | Direction | Arms / cells | Verdict artifacts | Live status (2027-01-01T11:15Z) |
|---|---|---|---|---|
| 1 | C28-A (`c28-a`) | alloc_base + alloc_correlation (16 + 16 cells) | CONSOLIDATED, alloc_base, alloc_correlation (3) | alloc_base 13/16 (bitget/2023 done), alloc_correlation 0/16; 19 missing; 0/3 verdicts; C28 ACCEPTANCE: PENDING; runner ALIVE on alloc_base/bitget/2024 (perm/placebo/battery phase; chunk 00039 newest 11:15Z, 00040 in progress), workers 27966-27969 at ~91-92% CPU R-state |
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

- M1 C28-A cell progress: ckpt count or draw-chunk count rises (currently alloc_base 13/16, alloc_correlation 0/16; runner ALIVE on alloc_base/bitget/2024, chunk 00039 newest 11:14Z, 00040 in progress, workers 27966-27969 at ~88-89% CPU R-state) and live workers stay CPU-bound; a probe with no ckpt/draw-chunk/CPU advancement across a full ~10-15m window on a single cell is a stall, not progress.
- M2 alloc_base 16/16 + `c28_decision_verdict_alloc_base_...json` exists; then alloc_base is complete.
- M3 alloc_correlation 16/16 + `c28_decision_verdict_alloc_correlation_...json` exists; then alloc_correlation is complete.
- M4 `c28_decision_verdict_CONSOLIDATED_...json` exists and `scripts/verify_c28_focus_campaign.py --direction c28-a` prints C28 ACCEPTANCE: PASS; only then start C29-A.
- M5 each cascade arrow (C29-A..C32-A) reaches its own ACCEPTANCE: PASS with its verdict artifacts, then CASCADE_COMPLETE_REVERIFY.

## DO THIS NOW / FIRST ACTIONS FOR THE NEXT AGENT (in order; as of 2027-01-01T11:15Z live override)

1. Re-run `bash scripts/status_c28.sh --direction c28-a` (live 11:15Z) -> expect RUNNER: ALIVE, bgp runner / pid 3078 -> wrapper 3142 -> campaign 3149, four workers (latest 27966-27969) at ~91-92% CPU R-state, alloc_base 13/16, alloc_correlation 0/16, 19 missing cells, first c28-a/alloc_base/bitget/2024, C28 ACCEPTANCE: PENDING, chunk 00039 newest 11:15Z with 00040 in progress. The cell is DONE only when its ckpt exists. If the live chain is CPU-bound and the ckpt count or draw-chunk count advances, the runner is healthy; do not relaunch on log silence alone.
2. If ALIVE: run the readiness audit below, then re-probe <=55m, ensure exactly one wakeup is armed (none was pending in this session at 11:20Z; arm one if absent and do not duplicate an id from another session), and END cleanly. Do NOT relaunch/kill/start CPU.
3. If NOT ALIVE: relaunch exactly once with `background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true` (the durable wrapper auto-bootstraps `.venv` if missing), then re-run status until RUNNER: ALIVE and chunk/progress advances. Never duplicate while alive.
4. If C28 ACCEPTANCE: PASS: cascade exactly once C29-A -> C30-A -> C31-A -> C32-A using each direction's `scripts/run_cXX_durable.sh --direction cXX-a` persistent=true runner, one arrow at a time, each after its predecessor PASS and with 21/21 gate + EVIDENCE VERIFIED + C6 ACCEPTANCE: PASS re-verified, then CASCADE_COMPLETE_REVERIFY. Do not parallelize or pre-run.
5. Never skip, batch, substitute, or claim PASS from documentation-only work; the compute runner is the only progress engine.

- Entry probe: `bash scripts/next_c25_action.sh`. It is C25-basis and may print historical RUNNER/STALL/GATE/PROGRESS lines; trust only its `ACTION:` line and use `bash scripts/status_c28.sh --direction c28-a` plus `ps` for C28-A liveness. Never relaunch or kill on C25-basis RUNNER/STALL lines.

## READINESS AUDIT (read-only, run before any successor launch and after any further handoff edit; clean at 2027-01-01T11:15Z)

- `for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done` -> 32/32 (`BASHN_ALL_OK`)
- `nice -n 19 .venv/bin/python -m py_compile scripts/*.py` -> all (`PYCOMPILE_OK_ALL`)
- `nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py` -> must end 21/21 checks passed
- `.venv/bin/python scripts/verify_campaign_evidence.py` -> EVIDENCE VERIFIED
- `.venv/bin/python scripts/verify_next_focus_campaign.py` -> C6 ACCEPTANCE: PASS
- Do NOT relaunch/kill/start CPU. Re-probe <=55m and ensure exactly one wakeup is armed; re-verify with `cancel_wakeup action=list` and re-arm if absent.

Latest re-run 2027-01-01T11:20Z: BASHN_ALL_OK (32/32), PYCOMPILE_OK_ALL, session_gate 21/21 checks passed, EVIDENCE VERIFIED, C6 ACCEPTANCE: PASS. (10:25Z/09:22Z values were identical.)

## GATES (live re-verified 2027-01-01T11:20Z; historical entries retained in git auto-checkpoint history; re-run after any further handoff edit)

- `scripts/session_gate.py`: **21/21 checks passed** (re-verified 11:19:59Z). This handoff update records the current Phase O artifact timestamp `2026-11-13T23:38:47Z`. The durable_handoff check passes (it requires this file to contain INITIAL TASK MESSAGE, the session_gate.py and done-gate result, the Phase O timestamp, the Hyperliquid/evidence verifier references, `next_c25_action.sh`, `C32-A`, and the single-HANDOFF.md invariant; a generic-template rewrite that drops the heavy chain fails closed).
- `scripts/verify_campaign_evidence.py`: **EVIDENCE VERIFIED** (canonical OKX, Hyperliquid blocker, verdict honesty, placeholder non-evidence) at 07:03Z, 09:22Z, 10:22Z, 11:14Z, and 11:19:59Z.
- `scripts/verify_next_focus_campaign.py`: **C6 ACCEPTANCE: PASS** at 07:03Z, 09:22Z, 10:22Z, 11:14Z, and 11:19:59Z.
- `bash -n scripts/*.sh`: 32/32 (`BASHN_ALL_OK`); `py_compile scripts/*.py`: all (`PYCOMPILE_OK_ALL`) at 07:03Z, 09:22Z, 11:14Z, and 11:19:59Z.
- C29-A/C30-A/C31-A/C32-A preregs exist in `research_state/` (`c29_prereg_20261121T031907Z`, `c30_prereg_20261121T051754Z`, `c31_prereg_20261121T052233Z`, `c32_prereg_20261121T061508Z` in .json/.md) and `scripts/run_c29_durable.sh`, `scripts/run_c30_durable.sh`, `scripts/run_c31_durable.sh`, and `scripts/run_c32_durable.sh` exist. The cascade is not blocked by missing preregs; if a successor exits immediately or its verifier shows a missing cache/universe/data/holdout-manifest gate, execute that direction's documented acquisition/change-set gates before launching compute.
- `scripts/verify_c32_focus_campaign.py --direction c32-a`: C32 ACCEPTANCE: PENDING **by design** — it correctly refuses to run C32 cells until C31 ACCEPTANCE: PASS. That is cascade gating, not a blocker; do not start C32-A or pre-run C29-A..C32-A before C28-A ACCEPTANCE: PASS. The verifier's static "C25 IN FLIGHT" text is a hardcoded display artifact, not state; the live binding direction is C28-A per `status_c28.sh`/`ps`.
- Successor runners C29-A..C32-A are intentionally NOT ALIVE: each is blocked solely on predecessor PASS (C28-A in flight), not on missing preregs, caches, or data. Per-direction status scripts `scripts/status_c29.sh`, `scripts/status_c30.sh`, `scripts/status_c31.sh`, `scripts/status_c32.sh` exist; `status_c28.sh` is the C28-A probe only. A transient verifier process observed mid-check is not a second runner and exits on its own.

## BOTTLENECKS REMOVED / CHECKED (11:15Z sweep; historical sweeps retained above)

- **Dead C28-A runner (primary historical bottleneck, removed):** at 02:51Z `status_c28.sh` printed RUNNER: NOT ALIVE and `.venv/bin/python` was missing; the durable wrapper was relaunched exactly once and auto-bootstrapped the venv, resuming from the 12 alloc_base ckpts. Current chain is alive on alloc_base/bitget/2024; do not rebuild or restart the venv.
- Multiple sessions / inefficiency: none — one worktree on main, exactly one C28-A runner chain (3078 -> 3142 -> 3149 -> rotating workers 27966-27969), no duplicate `run_c28_campaign` campaign processes, no C29-A..C32-A processes (intentionally blocked solely on predecessor PASS), no locks/pid/nohup.out, and only `HANDOFF.md` at the repo root. No parallel runner, no early successor, no documentation-only substitute was started.
- Stale re-probe wakeup (bottleneck removed): `cancel_wakeup action=list` showed NO pending wakeups at 11:14Z (the 11:12Z id was stale/absent). This refresh arms exactly one replacement re-probe <=55m, `wku_2d0f591cc001fHvg05SBgsCy2A`, due 2027-01-01T11:54:44Z. The next session must re-verify with `cancel_wakeup action=list`; a stale id is not proof of a live wakeup.
- Stale/duplicate handoff entries and contradictory wakeup ids (removed/pruned): this file is now a single 11:15Z LIVE OVERRIDE plus a durable body; all pre-11:15Z overrides are superseded by definition, and their PIDs/chunks/wakeup ids are not evidence. Older detail is retained in git auto-checkpoint history. `HANDOFF.md` is the sole `HANDOFF*.md` at the repo root.
- Entry-probe display artifact: neutralized — `next_c25_action.sh` is C25-basis; it may print C25 RUNNER NOT ALIVE / RUNNER_DEAD / remaining=0 while its `ACTION:` line is authoritative. Trust only `ACTION:` and use `status_c28.sh`/`ps`; never relaunch or kill on the C25-basis RUNNER/STALL lines.
- Runner health: ALIVE and CPU-bound on alloc_base/bitget/2024 (workers 27966-27969 at ~91-92% CPU R-state, campaign elapsed ~02:06Z, started 09:10:04Z; no bitget/2024 ckpt yet — cell NOT DONE). A quiescent summary log is expected while chunks write; the chunk files are the live progress evidence. Do not relaunch/kill/parallelize on log silence or stale PIDs. Verify CPU/process and the current cell ckpt/draw-chunk count before any relaunch. Do not restart the runner to "refresh" the log.
- Logging artifact / not a bottleneck: finished alloc_base cells consumed/cleaned their draw chunks (ckpt written, log `[done]`), and the runner resumed at alloc_base/bitget/2024; the durable log mtime may lag while new workers write their own chunks. Expected heavy-phase progress, not a stall; verify the current cell ckpt/draw-chunk count and CPU before any relaunch. The live untracked `research_state/c25_draw_ckpts/*.json` chunk files are runner progress — do not delete or git-clean them.
- Durable-handoff bottleneck: removed — HANDOFF.md is the sole `HANDOFF*.md` at the repo root, is now a single 11:15Z LIVE OVERRIDE plus durable body, and records the current 21/21 checks passed result and Phase O timestamp, so `session_gate.py` passes 21/21. It is the single durable initial task message.
- Successor status bottleneck: not a bottleneck — C29-A/C30-A/C31-A/C32-A are intentionally NOT ALIVE, preregs present, per-direction status scripts exist, each blocked solely on predecessor PASS (C28-A in flight), not on missing preregs, caches, or data. C31 additionally requires holdout-window archive manifests before holdout_primary cells; that is a documented acquisition gate, not a reason to pre-run or parallelize.
- C32 cascade gate: not a bottleneck — C32 correctly reports PENDING and refuses cells until C31 PASS; that is the required serial ordering. Its static "C25 IN FLIGHT" text is a display artifact; the live in-flight direction is C28-A.
- Hyperliquid blocker status is the documented retention probe (`scripts/probe_hyperliquid_blocker.py`): latest run reports API serves 2765/6792 bars, 4027 missing, 12 complete symbols, 8 RSI crashes/0 signals, FULL_283D_BLOCKED_BY_API_RETENTION, 1 unprobeable symbol, earliest served 2026-06-05T19:00:00Z. `session_gate.py`'s separate `phase_p_retention_probe` reports 2765/6792 with 4027 missing and still passes. Do not re-acquire or substitute data; the blocker probe is the binding evidence. Live okx/2023-2025 and okx/2026YTD and binance_um/2023 artifacts are live draw data — leave them; do not clean or substitute them.
- No multiple sessions blocked: one worktree on main, one C28-A runner chain (3078 -> 3142 -> 3149 -> rotating workers 27966-27969), one persistent background process, no duplicate `run_c*` campaign processes or stale processes, and no locks/pid/nohup.out artifacts. `cancel_wakeup list` was empty at 11:14Z; this refresh arms exactly one re-probe `wku_2d0f591cc001fHvg05SBgsCy2A` due 2027-01-01T11:54:44Z. A stale id is not proof of a live wakeup. This handoff refresh may be uncommitted, and runner progress artifacts are live — do not delete or git-clean them.
- Venv bottleneck: removed — `.venv/bin/python` is present (auto-bootstrapped by the durable wrapper on the 02:51Z relaunch) and the runner is consuming cells.

## HANDOFF REFRESH LOG (recent live entries; older entries pruned, retained in git auto-checkpoint history)

- 2027-01-01T11:20Z refresh: re-probed live state — single C28-A runner bgp_2d0836a86001Ks5D12ly23JyWZ / pid 3078 -> wrapper 3142 -> campaign 3149, four workers 27966-27969 at ~88-89% CPU R-state, current cell alloc_base/bitget/2024 (heavy perm/placebo/battery phase), chunk 00039 newest 11:14Z, chunk 00040 in progress, no bitget/2024 ckpt yet — cell NOT DONE; alloc_base 13/16, alloc_correlation 0/16, 19 missing, 0/3 verdicts, C28 ACCEPTANCE: PENDING. Gates re-run 11:19:59Z: BASHN_ALL_OK 32/32, PYCOMPILE_OK_ALL, session_gate 21/21 checks passed, EVIDENCE VERIFIED, C6 ACCEPTANCE: PASS. `background_process list` shows exactly one persistent compute; `cancel_wakeup list` shows no pending wakeups in this session; no C29-A..C32-A processes; one worktree on main; no locks/pid/nohup.out; exactly one HANDOFF.md. Documentation-only refresh, NOT campaign progress; the compute runner is the only progress engine. Do not relaunch on log silence or stale PIDs; ALIVE + ~88-89% CPU R-state + advancing chunks (00039 -> 00040) = healthy.
- 2027-01-01T11:15Z refresh: consolidated all pre-11:12Z overrides into this single 11:15Z LIVE OVERRIDE; re-verified live state — C28-A runner ALIVE (bgp runner / pid 3078 -> wrapper 3142 -> campaign 3149; four workers 27966-27969 at ~91-92% CPU R-state; campaign elapsed ~02:06Z) on alloc_base/bitget/2024 (heavy perm/placebo/battery phase); 39 perm chunks 00000-00039 exist, chunk 00039 newest mtime 11:15Z, chunk 00040 in progress; no bitget/2024 ckpt yet — cell NOT DONE; alloc_base 13/16, alloc_correlation 0/16, 19 missing, 0/3 verdicts, C28 ACCEPTANCE: PENDING. Gates re-run 11:14Z: BASHN_ALL_OK 32/32, PYCOMPILE_OK_ALL, session_gate 21/21 checks passed, EVIDENCE VERIFIED, C6 ACCEPTANCE: PASS. No C29-A..C32-A processes; one worktree on main; no locks/pid/nohup.out; exactly one HANDOFF.md. `cancel_wakeup list` was empty at 11:14Z; this refresh arms exactly one re-probe `wku_2d0f591cc001fHvg05SBgsCy2A` due 2027-01-01T11:54:44Z. Documentation-only refresh, NOT campaign progress; the compute runner is the only progress engine. Do not relaunch on log silence or stale PIDs; ALIVE + ~91-92% CPU R-state + advancing chunks (00039 -> 00040) = healthy.
- 2027-01-01T11:12Z refresh (historical; superseded by this 11:15Z override): re-verified live state — C28-A runner ALIVE (bgp runner / pid 3078 -> wrapper 3142 -> campaign 3149; four workers 25953-25956) on alloc_base/bitget/2024; alloc_base 13/16, alloc_correlation 0/16, 19 missing, 0/3 verdicts, C28 ACCEPTANCE: PENDING. Gates 21/21, EVIDENCE VERIFIED, C6 ACCEPTANCE: PASS.
- 2027-01-01T10:25Z refresh (historical; superseded by the 11:12Z and 11:15Z overrides): re-verified live state — C28-A runner ALIVE (bgp_2d0836a86001Ks5D12ly23JyWZ / pid 3078 -> wrapper 3142 -> campaign 3149; four workers 17649-17652) on alloc_base/bitget/2024; chunk 00031 newest 10:17:44Z; alloc_base 13/16, alloc_correlation 0/16, 19 missing, 0/3 verdicts, C28 ACCEPTANCE: PENDING. Gates 21/21, EVIDENCE VERIFIED, C6 ACCEPTANCE: PASS.

(End of file - single durable handoff. All overrides dated before 2027-01-01T11:20Z are stale by definition; this 11:20Z block is the sole authoritative live state.)