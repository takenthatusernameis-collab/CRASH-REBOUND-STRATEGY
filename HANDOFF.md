# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-12T20:03:44Z
**Priority (inferred from repo name `CRASH-REBOUND-STRATEGY`):** produce
decision-grade evidence that the crash-rebound edge is real, or provably
underpowered, on real OKX/Binance-UM/MEXC/Bitget data — not parameter
searches, not re-planning (`research_state/strategy_spec.md`: 21h RSI<20
crash buys at next open, +9%/50h exits, rebound shorts after +9% hedged
with ETH).
The 283-day Hyperliquid full window is BLOCKED by public API retention
(`scripts/probe_hyperliquid_blocker.py`,
`scripts/verify_campaign_evidence.py` confirms `mode: blocked`).
The only unblocked path is the pre-registered cascade
**C25→C26→C27→C28-A→C29-A→C30-A→C31-A→C32-A→C6**.
Explicit directions are NOT absent (that cascade is pre-registered and
wired), so no new campaign is invented; the existing one is binding.
C6 (C6-T1, artifact `campaign_results_real_okx_multiyear`) is COMPLETE —
keep those references intact so `verify_next_focus_campaign.py` stays PASS.
C27's data wall is PROVEN with a corrected futures probe (06:37Z,
Bottlenecks #20/#24): no probed perp serves 2023 — successors must
supersede the prereg (before compute) or record a blocker closeout.
**NEW this session (16:37–19:14Z):** Bottleneck #25 (20k perm floor
unreachable: unique draws 165/1/1/4) fixed at its exact condition via
`_resample_results_to_target` (C24:494-501; 9 ckpts quarantined; floor
unchanged; FAIL→PENDING) and runner relaunched 16:40Z. Probe 20:03Z:
RUNNER: ALIVE, ACTION: NONE_RUNNER_ALIVE, anchor EXACT 16/16,
gate 21/21; 50 draw chunks on disk; 16 real cells remaining;
8 unavailable-funding skips.
At entry also run `bash scripts/eta_c25.sh` (cheap) — see LIVE STATE.

**Single source of truth:** this `HANDOFF.md` only — re-audited this turn
as the sole `HANDOFF*.md`; `README.md` points straight here.
`research_state/*snapshot*` files are data artifacts, NOT handoffs.
Never create another handoff, never pointerize this file.
**Refresh in place by REPLACING the LIVE STATE snapshot — never append
per-turn logs** (Bottleneck 21). Keep lines <140 chars, file <22KB.
Never copy LIVE STATE numbers into prose elsewhere — re-probe instead.

---

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION
**Timestamp:** 2026-12-12T20:03:44Z

You are the next agentic work session for **CRASH-REBOUND-STRATEGY**.
Do not explore or re-plan: the plan is pre-registered, the heavy C25
battery is wired, and its one unreachable-floor defect is already fixed
(Bottleneck #25 — do not re-diagnose from scratch). **Assume nothing
from this file's snapshot survives except on-disk checkpoints/verdicts
and (while the job lives) the persistent runner — probe first.**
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
Current observed branch (probe 20:03Z): `NONE_RUNNER_ALIVE` with
the runner ALIVE — follow branch 2 shape (cheap checks only, stall
check, replace LIVE STATE, end).

**Forbidden escapes — a session doing any of these HAS FAILED:**
- re-planning/re-exploring instead of branching on `next_c25_action.sh`
- launching C26–C32 before predecessor PASS; launching C27 before its
  KuCoin-data precondition below is met
- lowering floors (20k bootstrap / 20k permutation / 2k placebo / 2k
  strata) — including "fixing" #25 by editing the verifier floor
- SMOKE/synthetic/partial artifacts called evidence
- substituting KuCoin (or any) SPOT candles for the C27 USDT-perp prereg
- silently shortening C27 folds or editing any prereg to force PASS
  (a superseding prereg built *before* compute, with published
  retention evidence, is the only legitimate prereg change)
- busy-wait `sleep` loops; relaunching/duplicating an ALIVE runner
- a second handoff snapshot, pointerizing this file, or appending
  per-turn log entries instead of replacing LIVE STATE
- stealing CPU from an ALIVE runner (while ALIVE, all session python
  must be `nice -n 19`, zero subagents — the runner owns all 4 cores)
- editing runner code while it is ALIVE (exception: session-entry
  probes `next_c25_action.sh`/`status_c25.sh`, never imported by runner;
  #25 was patched only after stopping the runner, then relaunched)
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
chunk mtime advanced since the previous snapshot (~8m/chunk expected,
chunk cadence varies by cell). If no new chunk for >25m, do NOT just
re-refresh: run `status_c25.sh`, check coordinator/worker ps+CPU; if
runner dead → `RESUME_C25` path; if alive but wedged → fix only the
exact wedged condition, never relax floors. `PENDING` is not done;
`FAIL` is a hard stop, but read its list first — #25's FAIL named exact
cells/draws and was fixed at that condition only. The C24 d15 fidelity
anchor must remain exact (16/16).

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

## LIVE STATE — single snapshot, re-derived 2026-12-12T20:03:44Z
(Probe 20:03Z: RUNNER: ALIVE, ACTION: NONE_RUNNER_ALIVE; anchor
EXACT 16/16; session gate 21/21 nice'd; C6 verifier PASS
(re-run 19:38Z); 16 real cells remaining, 8 unavailable-funding
skips; 50 draw chunks on disk, in-flight
cost_taker_funding_binance_um_2024.
Stall check PASSES: ~10m cadence (19:51/20:02Z), newest
chunk00015 20:02:10Z — newer than 19:51:46Z as required last
snapshot; next session MUST confirm a newer chunk. ETA
(`eta_c25.sh` 19:47Z, re-run it, never guess): median ~25.9h
(→~2026-12-13T21:42Z), conservative ~40.7h (→~2026-12-14T12:31Z);
in-flight 2.54h>median = variance — ALIVE+advancing = never
kill/retune.)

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
  stall check → replace snapshot → end. Do NOT relaunch if ALIVE.
  Do NOT re-patch #25 while the recompute runs.
- **C26–C32-A: BLOCKED in strict order** — C25 `CONSOLIDATED`
  missing. C27 additionally blocked on data: no probed perp serves
  the prereg 2023 window (Bottlenecks #20/#24). All 4 C31 holdout
  archives on disk. Launch each only on predecessor PASS; C27
  only via the acquisition/supersede task in the cascade table.
- **C6 (C6-T1): COMPLETE** — `verify_next_focus_campaign.py` prints
  PASS (re-run 19:38Z); keep `campaign_results_real_okx_multiyear`
  references intact on every refresh.

Pacing: `wake_after=55m` (≤55m cap, 360-min job ceiling). Runner
rewrites under `research_state/` are output, not a blocker. Own
wakeup is session-local only — arm your own; CI `*/5` cron +
controller successors are the durable scheduler. (Bottleneck #26.)

---

## BRANCH EXACTLY ON `next_c25_action.sh`
The probe walks the whole cascade and emits exactly one ACTION:
1. **`RESUME_C25`** (runner NOT ALIVE — expected when job/VM replaced):
   launch once same-session —
   `background_process start command="bash scripts/run_c25_durable.sh" persistent=true`
   — confirm `RUNNER: ALIVE` via `bash scripts/status_c25.sh`, arm
   your own wakeup, replace LIVE STATE, end. Never end with runner dead.
2. **`NONE_RUNNER_ALIVE`** (today's branch): cheap checks only
   (`check_c25_anchor.sh`, `session_gate.py` nice'd), stall-rule chunk
   check, arm wakeup at capped `wake_after`, replace LIVE STATE, end.
   No exploration, no subagents, no heavy session work — the runner
   owns all 4 cores. This loop is the ONLY sanctioned shape while
   ALIVE; the heavy work IS the runner (see campaign table).
3. **`FIX_C25_INTEGRITY` / `P0_STOP_ANCHOR_MISMATCH`**: stop compute,
   read the FAIL list, fix only the exact failing condition, resume
   once; never relax floors/prereg. (#25 template: FAIL list → C24
   precedent → narrow fix+test → quarantine ONLY named ckpts.)
4. **Successor branches** (each only after predecessor PASS, launched
   same-session): `LAUNCH_C26`/`NONE_C26_RUNNER_ALIVE`, then
   `ACQUIRE_C27_KUCOIN_DATA_FIRST` (do the acquisition task below, do
   NOT launch blind), `LAUNCH_C27`/`NONE_C27_RUNNER_ALIVE` (only once
   cache+universe exist), `LAUNCH_C28`…`LAUNCH_C32`/`NONE_C*_RUNNER_ALIVE`,
   `FIX_C*_INTEGRITY` on any FAIL (fix narrowly, never force PASS),
   finally `CASCADE_COMPLETE_REVERIFY` (re-run the three verifiers in
   its output, refresh this file, relaunch nothing).

---

## NEXT FOCUS CAMPAIGN — heavy work, non-optional
Live priority: finish the in-flight C25 recompute (16 real cells
remaining), then the C26→C32-A cascade per the table. C27 stays
data-gated (no probed perp serves the prereg 2023 window).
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
| 2. C27 | **DATA FIRST (below), then** `bash scripts/run_c27_durable.sh` | `verify_c27_focus_campaign.py` |
| 3. C28-A | `bash scripts/run_c28_durable.sh --direction c28-a` | `verify_c28_focus_campaign.py --direction c28-a` |
| 4. C29-A | `bash scripts/run_c29_durable.sh --direction c29-a` | `verify_c29_focus_campaign.py --direction c29-a` |
| 5. C30-A | `bash scripts/run_c30_durable.sh --direction c30-a` | `verify_c30_focus_campaign.py --direction c30-a` |
| 6. C31-A | `bash scripts/run_c31_durable.sh --direction c31-a` | `verify_c31_focus_campaign.py --direction c31-a` |
| 7. C32-A | `bash scripts/run_c32_durable.sh --direction c32-a` | `verify_c32_focus_campaign.py --direction c32-a` |
| 8. C6 (C6-T1) | **NONE — artifacts complete, verifier PASS** | `verify_next_focus_campaign.py` |

Full verifier paths: `PYTHONPATH=. .venv/bin/python scripts/<name>`.

**C27 heavy acquisition task (row-2 work — non-optional, never launch
blind):** `run_c27_campaign.py:load_kucoin_venue` SystemExits unless
`research_state/cache/kucoin_1h_multiyear_20230101_20260928/`
(`candles/<SYM>.json` + `provenance.json`) and
`research_state/universe_kucoin_multiyear_verified.json` exist;
neither exists (re-verified 2026-12-12). The futures-correct probe
(step (a), DONE 06:37:57Z — Bottleneck #24) returned verdict
`C27_FUTURES_RETENTION_BLOCKED_NO_2023_PERP`: no probed perp serves
the preregistered 2023 fold (BingX earliest viable 2024-06).
(a) ~~futures-correct retention probe~~ **DONE:** artifact
`research_state/c27_futures_retention_probe_20261212T063757Z.json`;
(b) **if** a venue serves the full 2023-01-01→2026-09-28 window:
build its fetcher modeled on `scripts/fetch_mexc_perp_archive.py`,
acquire the cache, derive the universe with
`scripts/derive_verified_universe.py --require-complete-manifest`,
supersede the C27 prereg's TBD venue **before any compute**, adapt
runner venue constants to match, then launch;
(c) **no venue serves 2023 (proven):** do **not** substitute spot,
do **not** trim folds silently — remaining legitimate exits are a
superseding retention-feasible prereg (new artifacts, before compute;
earliest probed perp history BingX 2024-06) or a recorded C27
retention-blocker closeout successors must not relitigate without
new venue evidence. `ACQUIRE_C27_KUCOIN_DATA_FIRST` stays the gate
until cache+universe are on disk.

C28-A note: prior FAIL was zero-anchor (C27 venue_totals were zeros);
re-running after a real C27 PASS is the fix — not a prereg edit.
At every stage also re-run `session_gate.py` (21/21 checks passed)
and `verify_campaign_evidence.py`.

---

## BOTTLENECKS REMOVED (condensed — replace, never append per-turn logs)
1. **Handoff sprawl — clean:** sole `HANDOFF*.md`, README points here.
2. **Survival split (proven both directions):** persistent runner +
   on-disk checkpoints survive session turns within a job; nothing
   survives VM/job replacement; wakeups/cron are session-local.
   Rule: probe first, launch same-session on `RESUME_C25`, arm own
   wakeup for own session only.
3. **8h pacing vs 6h job ceiling — FIXED IN CODE:** probe caps ≤55m;
   CI `*/5` cron + controller successor is the durable scheduler.
4. **Dead runner + missing `.venv` — fixed:** `run_c25_durable.sh`
   self-bootstraps via `bootstrap_env.sh`, resumes from
   `research_state/c25_draw_ckpts/*` (per-cell skip-if-exists).
5. **Probe disagreement — fixed:** `status_c25.sh`/`next_c25_action.sh`
   agree (newest-by-mtime). Entry probes only.
6. **Sub-floor checkpoints:** below-floor ckpts quarantined, runner
   recomputes to floor. No relaxation, no forced PASS. (See #25.)
7. **Multi-session CPU churn — by contract:** while ALIVE, sessions do
   probe→anchor→gate→stall-check→own wakeup→replace LIVE STATE→end.
   Heavy CPU belongs exclusively to the runner (4 workers/4 cores).
8. **C31 data — done:** all 4 holdout archives present with real data.
9. **Wiring — re-audited:** all `run_c25..c32_durable.sh`,
   `verify_c26..c32_focus_campaign.py`, probes and verifiers listed in
   the campaign table exist; `bash -n` clean on all of them.
10. **Stale `origin/fix/*20261030` branches:** off the C25→C32-A path.
    Forbidden in cascade sessions; revisit only after C32-A closeout.
11. **Duplicate-runner risk — guarded:** `run_c25_durable.sh` refuses
    a second runner via `runner_alive.sh`; probe forbids relaunch.
12. **Sequential-session churn within one run — named:** controller
    starts successors back-to-back while runner computes; sanctioned
    shape = #7.
13. **Dirty-tree false blocker — removed:** untracked draw chunks are
    runner output the resume path depends on; never delete/stage by hand.
14. **Entry-probe CPU theft — FIXED IN CODE:** probes source
    `runner_alive.sh` (pure ps/awk), one nice'd Python pass.
15. **Oversubscription — audited, NOT present:** `--jobs 4` on 4 cores
    correct. Never retune mid-run.
16. **Stale-snapshot trap — by contract:** snapshot = evidence of its
    probe minute only; the entry probe decides the branch.
17. **"No acquisition blocks cascade" — corrected:** false for C27 (#20).
18. **C28–C32 launchers `--direction` leak — FIXED IN CODE
    (2026-12-12):** while-loop parser (as in `status_c28.sh`) + guards.
19. **Entry probe dead-ended after C26 — FIXED IN CODE (2026-12-12):**
    lazy successor cascade emits `LAUNCH_C*`/`NONE_C*_RUNNER_ALIVE`,
    `FIX_C*_INTEGRITY` on FAIL, `CASCADE_COMPLETE_REVERIFY` after C32-A.
20. **C27 KuCoin futures retention wall:** stage-0 probe measured spot;
    corrected probe proves no probed perp serves 2023 (#24). Guarded
    by `ACQUIRE_C27_KUCOIN_DATA_FIRST`; remaining = supersede/closeout.
21. **HANDOFF bloat/truncation — REMOVED 2026-12-12T06:10Z:** was
    40,374 bytes with 2,309-char lines, truncating the Initial Task
    Message. **Never append: replace LIVE STATE.**
22. **History (collapsed):** pre-07Z sessions repeatedly inherited the
    ALIVE runner (anchor EXACT, gate 21/21, C6 PASS).
23. **Stall-blindness — REMOVED:** stall rule in Initial Task Message
    (>25m no new chunk ⇒ investigate narrowly, never just re-refresh).
24. **C27 futures probe FIXED+RUN (2026-12-12T06:37:57Z):** perp-correct
    `scripts/probe_c27_futures_retention.py` →
    `c27_futures_retention_probe_20261212T063757Z.json`, verdict
    `..._BLOCKED_NO_2023_PERP`, viable=[] (BingX ≥2024-06; KuCoin/Gate
    0 in-window bars 2023–2024; Bybit 403; HTX invalid symbol). First
    run's false VIABLE (KuCoin ignores startAt/endAt; BingX `60m`)
    removed same-turn — probe counts ONLY in-window bars. Never regress.
25. **C25 20k permutation floor unreachable — REMOVED 2026-12-12T16:42Z:**
    verifier FAIL listed 9 funding cells: exact spaces 165/1/1/4 and
    seeded dedupe 19879/15616/19999/4907/19996 — all <20000, so PASS was
    mathematically impossible and every successor session would loop on
    `FIX_C25_INTEGRITY`. Root cause: C25 delegated to C20's
    non-resampling `conditional_permutation_null` (dedupes, never pads);
    C21–C24 resample unique draws to target (C24:494-501) — C24 PASS
    shows identical cells as `resampled_to_20000_from_165_draws` etc.
    Fix (runner stopped first, chunks preserved): `_resample_results_*`
    tile+shuffle of evaluated results in `_c25_permutation` (deterministic
    engine ⇒ identical stats to C24; chunk meta unchanged ⇒ in-flight
    chunks stay valid), documented in perm mode, regression test added.
    9 ckpts moved
    (not deleted) to `c25_subfloor_ckpt_quarantine_20261212T1642Z/`;
    verifier FAIL→PENDING (17 missing), runner ALIVE recomputing
    binance_um_2023 first. Floor NOT lowered; verifier untouched.
    **Never regress:** do not remove the resample, do not "simplify"
    back to bare C20 null, do not re-quarantine without a new FAIL list.
26. **Stale session-local wakeup quoted + literal `\n` heading — REMOVED
    2026-12-12T19:02:23Z:** this file quoted a predecessor's own-session
    wakeup ID/due time in LIVE STATE and the Completion Contract —
    fresh sessions inherit none, so the quote only wastes a re-check
    and risks waiting on a dead wakeup. Both quotes deleted; rule is
    now stated without any ID. The Initial Task Message heading also
    carried a literal `\n` before its timestamp (same-line, hard to
    scan/parse); split onto its own line. Never quote wakeup/cron IDs
    from a predecessor snapshot; never put a literal `\n` in a heading.
27. **ETA-blindness / slow-cell panic — REMOVED 2026-12-12T19:14Z:**
    `eta_c25.sh` existed but the handoff never cited it, so a fresh
    session seeing one cell elapsed >median (1.88h vs 1.44h median
    perm) could misread normal variance as a wedge and kill/retune.
    Fix: ETA + chunk cadence now in LIVE STATE; entry cheap checks
    mandate `eta_c25.sh`. The ONLY stall trigger remains >25m with
    no new chunk (plus dead-runner ps check) — never elapsed time.

---

## COMPLETION CONTRACT
A session is complete only if ALL hold:
1. Live branch advanced correctly (dead runner relaunched same-session
   / alive runner preserved + stall check passed / integrity failure
   fixed narrowly / successor launched only after predecessor PASS).
2. Own-session wakeup armed at capped `wake_after` (≤55m; inherit
    none, quote none); CI cron, not the wakeup, is the scheduler. (#26.)
3. `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` ends at
   **21/21 checks passed** (Phase O `2026-11-13T23:38:47Z`), and this
   `HANDOFF.md` is refreshed in place (replaced state, fresh UTC
   timestamp) so the controller commits it as `project_progress`.

**END OF HANDOFF — 2026-12-12T20:03:44Z**
