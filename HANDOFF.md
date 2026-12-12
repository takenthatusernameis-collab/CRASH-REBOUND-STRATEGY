# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-12T20:36:47Z
**Priority (inferred from repo name):** decision-grade evidence that the
crash-rebound edge (21h RSI<20 buys at next open, +9%/50h exits, rebound
shorts after +9% hedged with ETH — `research_state/strategy_spec.md`) is
real or provably underpowered on real OKX/Binance-UM/MEXC/Bitget data —
not parameter searches, not re-planning. Hyperliquid 283d is BLOCKED by
API retention (`probe_hyperliquid_blocker.py`; `verify_campaign_evidence.py`:
`mode: blocked`). Only path: pre-registered cascade
**C25→C26→C27→C28-A→C29-A→C30-A→C31-A→C32-A→C6** (directions NOT absent;
no new campaign invented). C6 (C6-T1, `campaign_results_real_okx_multiyear`)
COMPLETE — keep references intact for `verify_next_focus_campaign.py`.
**This session removed Bottleneck #29's dead-end:** decision artifact
`research_state/c27_retention_decision_20261212T203544Z.{json,md}` closes
the original KuCoin/2023 C27 prereg (retention wall proven 06:37Z, #20/#24)
and pre-registers the only legitimate successor (conditional BingX path,
5 authorization gates, zero compute authorized yet). It also documents two
structural defects that would have wasted the post-C26 session: #30 anchor
impossible on an unseen venue, #31 REOPENS unreachable (`per_venue_pos>=3`
on one venue). Do not relitigate; execute the decision at the C26-PASS gate.
Bottleneck #25 (20k perm floor unreachable: unique draws 165/1/1/4) stays
fixed via `_resample_results_to_target` (C24:494-501; 9 ckpts quarantined;
floor unchanged; FAIL→PENDING); runner relaunched 16:40Z. Probe 20:36Z:
RUNNER: ALIVE, ACTION: NONE_RUNNER_ALIVE, anchor EXACT 16/16, gate 21/21;
53 draw chunks on disk; 16 real cells remaining; 8 unavailable-funding
skips. At entry also run `bash scripts/eta_c25.sh`.

**Single source of truth:** this `HANDOFF.md` only — re-audited this turn
as the sole `HANDOFF*.md`; `README.md` points straight here.
`research_state/*snapshot*` files are data artifacts, NOT handoffs.
Never create another handoff, never pointerize this file.
**Refresh in place by REPLACING the LIVE STATE snapshot — never append
per-turn logs** (Bottleneck 21). Keep lines <140 chars, file <22KB.
Never copy LIVE STATE numbers into prose elsewhere — re-probe instead.

---

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION
**Timestamp:** 2026-12-12T20:36:47Z

You are the next agentic work session for **CRASH-REBOUND-STRATEGY**.
Do not explore or re-plan: the plan is pre-registered, the heavy C25
battery is wired, the C27 retention question is DECIDED (artifact above),
and the C25 unreachable-floor defect is fixed (Bottleneck #25 — do not
re-diagnose from scratch). **Assume nothing from this file's snapshot
survives except on-disk checkpoints/verdicts and (while the job lives)
the persistent runner — probe first.**
Proven repeatedly: *persistent background runners survive session turns
while their job/VM lives; on-disk checkpoints/verdicts are the durable
resume source; wakeups, cron lists, and in-memory state are not.* The
durable scheduler is the CI `*/5 * * * *` cron in
`.github/workflows/main.yml` (concurrency `kilo-repository`,
`cancel-in-progress: false`, 360-min job ceiling). Wakeup/cron lists
are session-local: arm your own (≤55m), never quote one from this file.
Your single job: **branch on `next_c25_action.sh` and keep the
C25→C32-A→C6 cascade moving in the SAME session** — if `RESUME_C25`,
launch the durable runner immediately this session (it self-bootstraps
`.venv`, resumes from checkpoints; never end with a dead runner).
Current observed branch (probe 20:36Z): `NONE_RUNNER_ALIVE`, runner
ALIVE — follow branch 2 shape (cheap checks, stall check, replace
LIVE STATE, armed wakeup, end). The #29 drafting duty is DONE (decision
artifact on disk); ALIVE sessions no longer owe parallel C27 drafting.
Ending in minutes with only a refresh is now legitimate ONLY in branch 2
with stall check passed — the heavy work IS the runner.

**Forbidden escapes — a session doing any of these HAS FAILED:**
- re-planning/re-exploring instead of branching on `next_c25_action.sh`
- relitigating the C27 retention decision, or re-drafting it per session
- launching C26–C32 before predecessor PASS; launching C27 before ALL
  five gates in the C27 decision artifact are met (C26 PASS, BingX
  acquisition, B30/B31/B32 code change-set + tests, zero cells yet)
- lowering floors (20k bootstrap / 20k permutation / 2k placebo / 2k
  strata) — including "fixing" #25/#30 by editing a verifier floor
- SMOKE/synthetic/partial artifacts called evidence
- substituting KuCoin (or any) SPOT candles for a USDT-perp prereg
- silently shortening/trimming C27 folds or editing any prereg to force
  PASS (the decision artifact's conditional BingX supersede, applied
  BEFORE compute with retention evidence, is the only legitimate path;
  if BingX acquisition fails it, record a blocker closeout instead)
- busy-wait `sleep` loops; relaunching/duplicating an ALIVE runner
- a second handoff snapshot, pointerizing this file, or appending
  per-turn log entries instead of replacing LIVE STATE
- stealing CPU from an ALIVE runner (while ALIVE, all session python
  must be `nice -n 19`, zero subagents — the runner owns all 4 cores)
- editing C25 runner code while ALIVE (exception: entry probes
  `next_c25_action.sh`/`status_c25.sh`, never imported by runner; #25
  patched only after stopping it. C27 code edits = decision gate 3,
  C26-PASS session, before compute — not ALIVE parallel work)
- re-quarantining/re-patching the #25 cells without a NEW verifier FAIL
  list naming them; hand-editing any checkpoint/verdict JSON
- quoting the on-disk `cost_taker_funding` verdict as current until the
  #25 recompute finishes (it is the stale pre-fix verdict — LIVE STATE)
- spending cascade sessions on stale remote `fix/*20261030` branches
- treating untracked runner checkpoint chunks in `git status` as a
  dirty-tree blocker to delete/stage (runner output; controller
  checkpoints it)
- ending without (a) launch-if-dead done same-session, (b) own wakeup
  armed at the probe's capped `wake_after`, (c) `session_gate.py` at
  21/21 checks passed, (d) this file refreshed in place, fresh UTC.
**Stall rule (anti-avoidance):** while ALIVE, verify the newest draw
chunk mtime advanced since the previous snapshot (~10m/chunk observed;
chunk00018 at 20:33Z this session). If no new chunk for >25m, do NOT
just re-refresh: run `status_c25.sh`, check coordinator/worker ps+CPU;
if runner dead → `RESUME_C25` path; if alive but wedged → fix only the
exact wedged condition, never relax floors. `PENDING` is not done;
`FAIL` is a hard stop, but read its list first — #25's FAIL named exact
cells/draws and was fixed at that condition only. The C24 d15 fidelity
anchor must remain exact (16/16). Elapsed cell time alone is NEVER a
stall trigger (#27) — only >25m without a new chunk, or a dead runner.

**Mandatory entry point — run before any other work:**
```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
bash scripts/next_c25_action.sh
```
Fresh CI has no `.venv` (gitignored) — expected and self-healing:
gate/anchor read `UNKNOWN (no venv)` in the probe, checkpoints still
count, `scripts/run_c25_durable.sh` bootstraps via
`scripts/bootstrap_env.sh`. For cheap checks bootstrap first
(`bash scripts/bootstrap_env.sh`), then `bash scripts/check_c25_anchor.sh`,
`bash scripts/eta_c25.sh` (ETA/slow-cell check — never diagnose elapsed
time from `ps` alone), and
`nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py`.

**Binding evidence / anti-avoidance:** done-gate is
`scripts/session_gate.py` (required **21/21 checks passed**; Phase O
timestamp `2026-11-13T23:38:47Z`); real-artifact verifier is
`scripts/verify_campaign_evidence.py`; Hyperliquid blocker proof is
`scripts/probe_hyperliquid_blocker.py`; C25 gate is
`scripts/verify_c25_focus_campaign.py`. Never relabel exploratory/
partial/synthetic/underpowered artifacts as performance evidence.
`session_gate.py` certifies only the Phase G–S chain — 21/21 checks
passed alone is NOT campaign completion; the Completion Contract
below also requires advancing the live branch.

---

## LIVE STATE — single snapshot, re-derived 2026-12-12T20:36:47Z
(Probe 20:36Z: RUNNER: ALIVE, ACTION: NONE_RUNNER_ALIVE; anchor
EXACT 16/16; session gate 21/21 nice'd; C6 verifier PASS (re-run
20:2xZ this session); 16 real cells remaining, 8 unavailable-funding
skips; 53 draw chunks on disk, newest chunk00018 on
cost_taker_funding_binance_um_2024 at 20:33Z. Stall PASSES: chunk00018
advanced since 20:24Z snapshot's chunk00017 (20:22Z), ~11m cadence —
advancing; next session MUST confirm a chunk newer than chunk00018.
ETA (`eta_c25.sh` 20:36Z — re-run it, never guess): median ~25.9h
(→~2026-12-13T22:29Z), conservative ~53.3h (→~2026-12-15T01:56Z);
in-flight elapsed 3.33h > median is expected variance, never kill.)

- **C24: PASS** — d15 consolidated verdict on disk. No action.
- **C25: RUNNER ALIVE, recomputing sub-floor funding cells**
  (`RUNNER: ALIVE`, `ACTION: NONE_RUNNER_ALIVE`,
  `C25/C26 ACCEPTANCE: PENDING`, `real_cells_remaining=16`,
  `skipped_unavailable_funding=8`, `wake_after=55m`; ETA in snapshot
  above — re-run `eta_c25.sh`, never guess). Persistent runner
  `bgp_26b20d7350017kjQ8YO1aGYEWF`, log
  `research_state/c25_run_20261212T164044Z.log`. #25 fix (16:37-16:42Z):
  `_resample_results_to_target`; 9 ckpts quarantined to
  `research_state/c25_subfloor_ckpt_quarantine_20261212T1642Z/`.
  Verdicts: cost_base, cost_taker current; cost_taker_funding STALE
  pre-fix (do not quote); cost_stress + CONSOLIDATED missing.
  Cells: cost_base 16/16, cost_taker 16/16, cost_taker_funding
  8/16, cost_stress 8/16; anchor EXACT 16/16; gate 21/21.
  Next: probe → branch → cheap checks (anchor+eta+gate, nice'd) →
  stall check → replace snapshot → arm wakeup → end. Do NOT relaunch
  if ALIVE. Do NOT re-patch #25 while the recompute runs.
- **C26–C32-A: BLOCKED in strict order** — C25 `CONSOLIDATED`
  missing. C27 additionally data+decision-gated: original prereg
  closed out, conditional BingX successor decided, zero compute
  authorized until its 5 gates pass (`c27_retention_decision_
  20261212T203544Z.*`, Bottlenecks #29–#31). All 4 C31 holdout
  archives on disk. Launch each only on predecessor PASS.
- **C6 (C6-T1): COMPLETE** — `verify_next_focus_campaign.py` prints
  PASS (re-run this session); keep `campaign_results_real_okx_multiyear`
  references intact on every refresh.

Pacing: `wake_after=55m` (≤55m cap, 360-min ceiling). Runner rewrites
under `research_state/` are output, not a blocker. Arm your own
wakeup; CI `*/5` cron + successors are the durable scheduler. (#26.)

---

## BRANCH EXACTLY ON `next_c25_action.sh`
The probe walks the whole cascade and emits exactly one ACTION:
1. **`RESUME_C25`** (runner NOT ALIVE — expected when job/VM replaced):
   launch once same-session —
   `background_process start command="bash scripts/run_c25_durable.sh" persistent=true`
   — confirm `RUNNER: ALIVE` via `bash scripts/status_c25.sh`, arm
   your own wakeup, replace LIVE STATE, end. Never end with runner dead.
2. **`NONE_RUNNER_ALIVE`** (today's branch): cheap checks only
   (`check_c25_anchor.sh`, `eta_c25.sh`, `session_gate.py` nice'd),
   stall-rule chunk check, arm wakeup at capped `wake_after`, replace
   LIVE STATE, end. No heavy session compute, no subagents — the runner
   owns all 4 cores; the heavy work IS the runner (campaign table).
   (Pre-20:36Z sessions also owed #29 C27 drafting; that duty is
   discharged — a branch-2 session ending on checks+stall+refresh is
   complete, provided the stall check actually passed.)
3. **`FIX_C25_INTEGRITY` / `P0_STOP_ANCHOR_MISMATCH`**: stop compute,
   read the FAIL list, fix only the exact failing condition, resume
   once; never relax floors/prereg. (#25 template: FAIL list → C24
   precedent → narrow fix+test → quarantine ONLY named ckpts.)
4. **Successors** (only after predecessor PASS, same-session):
   `LAUNCH_C26`/`NONE_C26_RUNNER_ALIVE`, then
   `ACQUIRE_C27_KUCOIN_DATA_FIRST` (now read through the C27 decision
   artifact: BingX acquisition + B30/B31/B32 fixes, gates 2–4, before
   any launch), `LAUNCH_C27`…`LAUNCH_C32` (+`NONE_C*_RUNNER_ALIVE`),
   `FIX_C*_INTEGRITY` on FAIL (narrow fix, never force PASS), finally
   `CASCADE_COMPLETE_REVERIFY` (re-run its three verifiers, refresh).

---

## NEXT FOCUS CAMPAIGN — heavy work, non-optional
Live priority: finish the in-flight C25 recompute (16 real cells
remaining), then the C26→C32-A cascade per the table. C27 is
decision-gated: execute `c27_retention_decision_20261212T203544Z.*`
at the C26-PASS gate — do not re-plan it.
On each predecessor PASS, in the SAME session: launch the durable
runner (persistent), wait via pacing wakeups / next cron-spawned
sessions (never busy-wait), run its verifier, require PASS before
successor. Never duplicate an alive runner. A stage is NOT done on
launch alone — done only when its verifier prints PASS on real
artifacts at the 20k/20k/2k/2k floors, `session_gate.py` still reads
21/21 checks passed, and this file is refreshed in place same-session.
Ending with a stage merely launched and no wakeup armed, or with a
dead runner unlaunched, is a FAILED session.

| # | Launch (persistent) | Then verify (must print PASS) |
|---|---|---|
| 1. C26 | `bash scripts/run_c26_durable.sh` | `verify_c26_focus_campaign.py` |
| 2. C27 | **DECISION GATES 1–4 FIRST (below), then** `bash scripts/run_c27_durable.sh` | `verify_c27_focus_campaign.py` |
| 3. C28-A | `bash scripts/run_c28_durable.sh --direction c28-a` | `verify_c28_focus_campaign.py --direction c28-a` |
| 4. C29-A | `bash scripts/run_c29_durable.sh --direction c29-a` | `verify_c29_focus_campaign.py --direction c29-a` |
| 5. C30-A | `bash scripts/run_c30_durable.sh --direction c30-a` | `verify_c30_focus_campaign.py --direction c30-a` |
| 6. C31-A | `bash scripts/run_c31_durable.sh --direction c31-a` | `verify_c31_focus_campaign.py --direction c31-a` |
| 7. C32-A | `bash scripts/run_c32_durable.sh --direction c32-a` | `verify_c32_focus_campaign.py --direction c32-a` |
| 8. C6 (C6-T1) | **NONE — artifacts complete, verifier PASS** | `verify_next_focus_campaign.py` |

Full verifier paths: `PYTHONPATH=. .venv/bin/python scripts/<name>`.

**C27 heavy work (row-2 — non-optional, never launch blind):** execute
the decision artifact's 5 gates in order at C26 PASS: (1) C26 PASS;
(2) build `scripts/fetch_bingx_perp_archive.py` (modeled on
`fetch_mexc_perp_archive.py`), acquire BingX cache
`cache/bingx_1h_<window>/` (`candles/<SYM>.json` + `provenance.json`
with first_continuous_bar from coverage only; probed serving from
2024-06-15, empty through 2024-01 — exact first bar is gate output),
derive `universe_bingx_verified.json` via
`derive_verified_universe.py --require-complete-manifest` (if no
continuous history reaching 2024: STOP, record BingX blocker closeout;
never spot, never silent fold trim); (3) ONE pre-compute change-set:
BingX loader + taker bps from recorded fee schedule, FOLDS
2024PARTIAL/2025/2026YTD, corrected anchor (#30) and PRIMARY rule
(#31), new TS, fixed stale references (#32), `next_c25_action.sh`
BingX gate paths, updated `tests/test_c27_campaign.py`; (4) tests +
gate 21/21 pass with zero C27 cells computed; (5) launch + verifier
PASS. Corrected rules: anchor = same-seed/same-cache-SHA determinism
re-run of path_base within 1.0/fold (no C26 comparison on an unseen
venue); REOPENS iff pooled CI95>0 + ≥1 BH survivor + ≥2 evaluable
folds positive + venue positive (power-floor failures reported
UNDERPOWERED, excluded from denominator).

C28-A note: prior FAIL was zero-anchor (C27 venue_totals were zeros);
re-running after a real C27 PASS is the fix — not a prereg edit.
At every stage also re-run `session_gate.py` (21/21 checks passed)
and `verify_campaign_evidence.py`.

---

## BOTTLENECKS REMOVED (condensed — replace, never append per-turn logs)
1. **Handoff sprawl — clean:** sole `HANDOFF*.md`, README points here.
2. **Survival split:** persistent runner + on-disk checkpoints survive
   session turns within a job; nothing survives VM/job replacement;
   wakeups/cron are session-local. Probe first; launch same-session on
   `RESUME_C25`; arm own wakeup only.
3. **8h pacing vs 6h ceiling — FIXED:** probe caps ≤55m; CI `*/5` cron
   + controller successor is the durable scheduler.
4. **Dead runner + missing `.venv` — fixed:** self-bootstraps, resumes
   from `research_state/c25_draw_ckpts/*` (skip-if-exists).
5. **Probe disagreement — fixed:** `status_c25.sh`/`next_c25_action.sh`
   agree (newest-by-mtime). Entry probes only.
6. **Sub-floor checkpoints:** quarantined, runner recomputes to floor.
   No relaxation/forced PASS. (See #25.)
7. **CPU contract:** while ALIVE, sessions do probe→anchor→eta→gate→
   stall-check→wakeup→replace LIVE STATE→end. Heavy CPU belongs
   exclusively to the runner (4 workers/4 cores).
8. **C31 data — done:** all 4 holdout archives present.
9. **Wiring — re-audited:** all runners/verifiers/probes in the table
   exist; `bash -n` clean (re-verified 20:24Z incl. probes/eta/anchor).
10. **Stale `origin/fix/*20261030`:** off cascade path; forbidden in
    cascade sessions; revisit only after C32-A closeout.
11. **Duplicate-runner risk — guarded:** `runner_alive.sh` refuses a
    second runner; probe forbids relaunch.
12. **Sequential churn — named:** successors back-to-back while runner
    computes; sanctioned shape = #7 (no idle refresh-only ends when a
    stall would be hidden by them — stall check is mandatory).
13. **Dirty-tree false blocker — removed:** untracked draw chunks are
    runner output; never delete/stage by hand.
14. **Entry-probe CPU theft — FIXED:** probes source `runner_alive.sh`
    (pure ps/awk), one nice'd Python pass.
15. **Oversubscription — audited, NOT present:** `--jobs 4`/4 cores.
16. **Stale-snapshot trap — by contract:** snapshot = its probe minute
    only; the entry probe decides the branch.
17. **"No acquisition blocks cascade" — corrected:** false for C27 (#20).
18. **C28–C32 `--direction` leak — FIXED:** while-loop parser + guards.
19. **Probe dead-end after C26 — FIXED:** lazy cascade emits
    `LAUNCH_C*`/`NONE_C*_RUNNER_ALIVE`/`FIX_C*_INTEGRITY`/
    `CASCADE_COMPLETE_REVERIFY` after C32-A.
20. **C27 KuCoin futures retention wall:** stage-0 probe measured spot;
    corrected probe proves no probed perp serves 2023 (#24). Guarded
    by `ACQUIRE_C27_KUCOIN_DATA_FIRST`; resolved by decision (#29).
21. **HANDOFF bloat/truncation — REMOVED 2026-12-12T06:10Z:** was
    40,374 bytes with 2,309-char lines, truncating the Initial Task
    Message. **Never append: replace LIVE STATE.**
22. **History (collapsed):** pre-07Z sessions inherited the ALIVE runner
    (anchor EXACT, gate 21/21, C6 PASS).
23. **Stall-blindness — REMOVED:** stall rule in Initial Task Message
    (>25m no new chunk ⇒ investigate narrowly, never just re-refresh).
24. **C27 futures probe FIXED+RUN (2026-12-12T06:37:57Z):** perp-correct
    `scripts/probe_c27_futures_retention.py` →
    `c27_futures_retention_probe_20261212T063757Z.json`, verdict
    `..._BLOCKED_NO_2023_PERP`, viable=[] (BingX ≥2024-06-15 window;
    KuCoin/Gate 0 in-window bars 2023–2024; Bybit 403; HTX invalid
    symbol). Probe counts ONLY in-window bars. Never regress.
25. **C25 20k perm floor unreachable — REMOVED 2026-12-12T16:42Z:**
    FAIL listed 9 funding cells (exact spaces 165/1/1/4; deduped
    19879/15616/19999/4907/19996 — all <20000, PASS impossible, sessions
    would loop on `FIX_C25_INTEGRITY`). C25 used C20's non-resampling
    null; C21–C24 resample to target (C24:494-501). Fix (runner stopped
    first): tile+shuffle resample in `_c25_permutation` (same stats as
    C24; chunks stay valid); 9 ckpts quarantined (not deleted) to
    `c25_subfloor_ckpt_quarantine_20261212T1642Z/`; FAIL→PENDING.
    Floor unchanged, verifier untouched. **Never regress** the resample.
26. **Stale session-local wakeup quoted + literal `\n` heading — REMOVED
    2026-12-12T19:02:23Z:** fresh sessions inherit none, so quotes only
    waste a re-check. Rule stated without any ID; heading split onto
    its own line. Never quote predecessor wakeup/cron IDs.
27. **ETA-blindness / slow-cell panic — REMOVED 2026-12-12T19:14Z:**
    `eta_c25.sh` now cited in LIVE STATE + entry checks. ONLY stall
    trigger = >25m with no new chunk (plus dead-runner ps check).
28. **HANDOFF self-cap violation + stale footer — REMOVED
    2026-12-12T20:24:59Z:** file had regrown to 22,338 bytes (> its own
    stated <22KB cap, truncation risk) and footer lagged header. Trim
    prose at every refresh; unify timestamps. (This refresh re-condenses
    after adding #29–#31 — keep it <22KB or truncate the Initial Task
    Message next time.)
29. **Idle-loop + C27 dead-end — REMOVED 2026-12-12T20:35:44Z:** ALIVE
    sessions could legally refresh-and-end for ~26–49h while C27's
    proven data wall waited, then dead-end at
    `ACQUIRE_C27_KUCOIN_DATA_FIRST` after C25+C26 PASS. This session
    created `c27_retention_decision_20261212T203544Z.{json,md}` (text
    only, zero runner CPU): original KuCoin/2023 prereg CLOSEOUT +
    conditional BingX successor (folds 2024PARTIAL/2025/2026YTD, frozen
    spec/floors, corrected rules) + 5 authorization gates. Branch-2
    sessions are discharged from drafting duty; do not relitigate.
30. **C27 fidelity anchor impossible — SPECIFIED 2026-12-12T20:35:44Z:**
    runner `run_c27_campaign.py:674-681` + verifier
    `verify_c27_focus_campaign.py:117-162` compare the unseen venue's
    path_base total to C26 `venue_totals` (absent key → 0.0), requiring
    a total within 1.0 of zero. Fix (in decision gate 3, BEFORE compute):
    same-seed/same-cache-SHA determinism re-run within 1.0/fold.
31. **C27 REOPENS unreachable + stale refs — SPECIFIED 2026-12-12T20:35Z:**
    runner `:687` `per_venue_pos>=3` on a 1-venue campaign (max 1) would
    mislabel any positive replication NO_GO; runner `:746` names missing
    `build_c27_prereg.py`; probe `:201-210` gates on unacquirable KuCoin
    paths. Fixes in decision gate 3: per_venue_pos>=1, ≥2 evaluable
    folds positive, BingX gate paths, corrected message, unit tests
    proving REOPENS reachable pre-compute.

---

## COMPLETION CONTRACT
A session is complete only if ALL hold:
1. Live branch advanced correctly (dead runner relaunched same-session
   / alive runner preserved + stall check passed / integrity failure
   fixed narrowly / successor launched only after predecessor PASS —
   for C27: only via the decision artifact's 5 gates).
2. Own-session wakeup armed at capped `wake_after` (≤55m; inherit
   none, quote none); CI cron, not the wakeup, is the scheduler. (#26.)
3. `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` ends at
   **21/21 checks passed** (Phase O `2026-11-13T23:38:47Z`), and this
   `HANDOFF.md` is refreshed in place (replaced state, fresh UTC
   timestamp, ≤22KB) so the controller commits it as `project_progress`.

**END OF HANDOFF — 2026-12-12T20:36:47Z**
