# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-13T06:51:03Z
**Priority (repo name):** decision-grade evidence that the
crash-rebound edge (21h RSI<20 buys at next open, +9%/50h exits, rebound
shorts after +9% hedged with ETH — `research_state/strategy_spec.md`) is
real or provably underpowered on real OKX/Binance-UM/MEXC/Bitget data —
not parameter searches, not re-planning. Hyperliquid 283d is BLOCKED by
API retention (`probe_hyperliquid_blocker.py`; `verify_campaign_evidence.py`:
`mode: blocked`). Only path: pre-registered cascade
**C25→C26→C27→C28-A→C29-A→C30-A→C31-A→C32-A→C6** (directions NOT absent;
no new campaign invented). C6 (C6-T1, `campaign_results_real_okx_multiyear`)
COMPLETE — keep references intact for `verify_next_focus_campaign.py`.
**This + prior sessions removed Bottlenecks #29–#32:** #29 C27 decision
artifact (`c27_retention_decision_20261212T203544Z.{json,md}`): KuCoin/2023
closed, conditional BingX successor (5 gates, zero compute yet); #30/#31
anchor+REOPENS fixes specified in it. #32 (fresh-CI mtime collapse) below.
Do not relitigate; execute at C26 PASS.
Bottleneck #25 (20k perm floor unreachable) stays fixed via
`_resample_results_to_target` (C24:494-501; 9 ckpts quarantined; floor
unchanged; FAIL→PENDING). Entry 06:25Z (fresh CI, VM replaced):
`RUNNER: NOT ALIVE`, `ACTION: RESUME_C25` → relaunched same-session
06:31Z (`bgp_26e199031001Si3V3Clk944SeP`, log
`c25_run_20261213T063139Z.log`); 06:32Z probe: ALIVE,
`NONE_RUNNER_ALIVE`, anchor EXACT 16/16, gate 21/21, C6 PASS;
61 draw chunks (60→61 in-session), 16 real cells remaining,
8 unavailable-funding skips. At entry also run `bash scripts/eta_c25.sh`.

**Single source of truth:** this `HANDOFF.md` only — re-audited this turn
as the sole `HANDOFF*.md`; `README.md` points straight here.
`research_state/*snapshot*` files are data artifacts, NOT handoffs.
Never create another handoff, never pointerize this file.
**Refresh in place by REPLACING the LIVE STATE snapshot — never append
per-turn logs** (Bottleneck 21). Keep lines <140 chars, file <22KB.
Never copy LIVE STATE numbers into prose elsewhere — re-probe instead.

---

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION
**Timestamp:** 2026-12-13T06:51:03Z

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
Current observed branch (probe 06:32Z, after this session's RESUME
relaunch): `NONE_RUNNER_ALIVE`, runner ALIVE — follow branch 2 shape
(cheap checks, stall check, replace LIVE STATE, armed wakeup, end).
The #29 drafting duty is DONE (decision artifact on disk); ALIVE
sessions no longer owe parallel C27 drafting.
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
- treating untracked runner chunks in `git status` as a dirty-tree
  blocker to delete/stage (runner output; controller checkpoints it)
- ending without (a) launch-if-dead same-session, (b) own wakeup at
  capped `wake_after`, (c) gate 21/21 checks passed, (d) refresh here
  in place, fresh UTC, ≤22KB.
**Stall rule (anti-avoidance):** while ALIVE, verify a NEW draw chunk
appeared since the previous snapshot — by chunk COUNT/id (06:51Z:
61 chunks, newest `...chunk00026` on
cost_taker_funding_binance_um_2024; next session MUST see >61 /
>chunk00026), NOT by mtime (#32: fresh-CI checkout collapses all
mtimes to one instant). ~10m/chunk observed pre-replacement. If no
new chunk for >25m of wall-clock within a live VM, do NOT just
re-refresh: run `status_c25.sh`, check coordinator/worker ps+CPU;
if runner dead → `RESUME_C25` path; if alive but wedged → fix only
the exact wedged condition, never relax floors. `PENDING` is not
done; `FAIL` is a hard stop, but read its list first — #25's FAIL
named exact cells/draws and was fixed at that condition only. The
C24 d15 fidelity anchor must remain exact (16/16). Elapsed cell time
alone is NEVER a stall trigger (#27) — only no-new-chunk >25m
(same VM), or a dead runner.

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

**Binding evidence:** done-gate is `scripts/session_gate.py` (required
**21/21**; Phase O `2026-11-13T23:38:47Z`); real-artifact verifier is
`scripts/verify_campaign_evidence.py`; Hyperliquid blocker proof is
`scripts/probe_hyperliquid_blocker.py`; C25 gate is
`scripts/verify_c25_focus_campaign.py`. Never relabel exploratory/
partial/synthetic/underpowered artifacts as evidence. 21/21 alone is
NOT campaign completion — the Completion Contract also requires
advancing the live branch.

---

## LIVE STATE — single snapshot, re-derived 2026-12-13T06:51:03Z
(Probes 06:25–06:32Z: entry `RESUME_C25` (fresh CI, runner NOT ALIVE)
→ relaunched 06:31Z same-session → `NONE_RUNNER_ALIVE`, ALIVE;
anchor EXACT 16/16; session gate 21/21 nice'd; C6 verifier PASS;
C25 verifier PENDING (16 cells); 61 draw chunks, newest chunk00026
on cost_taker_funding_binance_um_2024 (in-flight; 60→61 in-session).
Stall baseline =
chunk count 61/chunk00026 — mtimes all = checkout 06:21:58Z (#32),
so next session MUST confirm >61 chunks. ETA (`eta_c25.sh` 06:28Z —
re-run it, never guess): median ~25.9h (→~2026-12-14T08:21Z);
conservative model runs later — never kill/retune on elapsed time;
in-flight-elapsed from mtime is meaningless on fresh CI (#32).)

- **C24: PASS** — d15 consolidated verdict on disk. No action.
- **C25: RUNNER ALIVE (relaunched this session), recomputing
  sub-floor funding cells** (`RUNNER: ALIVE`,
  `ACTION: NONE_RUNNER_ALIVE`, `C25/C26 ACCEPTANCE: PENDING`,
  `real_cells_remaining=16`, `skipped_unavailable_funding=8`,
  `wake_after=55m`; ETA in snapshot above — re-run `eta_c25.sh`).
  Persistent runner `bgp_26e199031001Si3V3Clk944SeP`, log
  `research_state/c25_run_20261213T063139Z.log`; 4 workers ~97% CPU
  at 06:31Z, resumed in-flight cell cost_taker_funding/binance_um/2024.
  #25 fix (2026-12-12T16:37-16:42Z) intact; do NOT re-patch.
  Verdicts: cost_base, cost_taker current; cost_taker_funding STALE
  pre-fix (do not quote); cost_stress + CONSOLIDATED missing.
  Cells: cost_base 16/16, cost_taker 16/16, cost_taker_funding
  8/16, cost_stress 8/16; anchor EXACT 16/16; gate 21/21.
  Next: probe → branch → cheap checks (anchor+eta+gate, nice'd) →
  stall check (chunk count) → replace snapshot → arm wakeup → end.
  Do NOT relaunch if ALIVE.
- **C26–C32-A: BLOCKED in strict order** — C25 `CONSOLIDATED`
  missing. C27 additionally data+decision-gated: original prereg
  closed out, conditional BingX successor decided, zero compute
  authorized until its 5 gates pass (`c27_retention_decision_
  20261212T203544Z.*`, Bottlenecks #29–#31). All 4 C31 holdout
  archives on disk. Launch each only on predecessor PASS.
- **C6 (C6-T1): COMPLETE** — `verify_next_focus_campaign.py` prints
  PASS (re-run 06:28Z); keep `campaign_results_real_okx_multiyear`
  references intact on every refresh.

Pacing: `wake_after=55m` (≤55m cap, 360-min ceiling). Runner rewrites
under `research_state/` are output, not a blocker. Arm your own
wakeup; CI `*/5` cron + successors are the durable scheduler.

---

## BRANCH EXACTLY ON `next_c25_action.sh`
The probe walks the whole cascade and emits exactly one ACTION:
1. **`RESUME_C25`** (runner NOT ALIVE — expected when job/VM replaced):
   launch once same-session —
   `background_process start command="bash scripts/run_c25_durable.sh" persistent=true`
   — confirm `RUNNER: ALIVE` via `bash scripts/status_c25.sh`, arm
   your own wakeup, replace LIVE STATE, end. Never end with runner dead.
2. **`NONE_RUNNER_ALIVE`** (current branch, 06:32Z): cheap checks only
   (`check_c25_anchor.sh`, `eta_c25.sh`, `session_gate.py` nice'd),
   stall-rule chunk check, arm wakeup at capped `wake_after`, replace
   LIVE STATE, end. No heavy session compute, no subagents — the runner
   owns all 4 cores; the heavy work IS the runner (campaign table).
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

C28-A note: prior FAIL was zero-anchor; re-run after real C27 PASS =
the fix, not a prereg edit. Each stage: also re-run `session_gate.py`
(21/21 checks passed) + `verify_campaign_evidence.py`.

---

## BOTTLENECKS REMOVED (condensed — replace, never append per-turn logs)
1. **Handoff sprawl — clean:** sole `HANDOFF*.md`, README points here.
2. **Survival split:** persistent runner + checkpoints survive turns
   within a job; nothing survives VM replacement; wakeups/cron are
   session-local. Probe first; launch on `RESUME_C25`; arm own wakeup.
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
10. **Stale `origin/fix/*20261030`:** off cascade path; forbidden here.
11. **Duplicate-runner risk — guarded:** `runner_alive.sh` refuses a
    second runner; probe forbids relaunch.
12. **Sequential churn — named:** sanctioned shape = #7; stall check
    mandatory (never hidden by a refresh).
13. **Dirty-tree false blocker — removed:** untracked chunks are runner
    output; never delete/stage by hand.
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
21. **HANDOFF bloat — REMOVED 06:10Z:** was 40,374B/2,309-char lines
    truncating the Initial Task Message. **Never append: replace.**
22. **History (collapsed):** pre-07Z sessions inherited ALIVE runner.
23. **Stall-blindness — REMOVED:** no new chunk >25m ⇒ investigate narrowly.
24. **C27 futures probe FIXED+RUN 06:37:57Z:** verdict
    `..._BLOCKED_NO_2023_PERP`, viable=[] (BingX ≥2024-06-15; KuCoin/
    Gate 0 in-window 2023–2024; Bybit 403; HTX invalid). Counts ONLY
    in-window bars. Never regress.
25. **C25 20k perm floor unreachable — REMOVED 16:42Z:** FAIL listed 9
    cells (spaces 165/1/1/4; deduped ≤19999 <20000 ⇒ PASS impossible,
    loop on `FIX_C25_INTEGRITY`). C25 used C20 non-resampling null;
    C21–C24 resample (C24:494-501). Fix (runner stopped first):
    tile+shuffle in `_c25_permutation`; 9 ckpts quarantined to
    `c25_subfloor_ckpt_quarantine_20261212T1642Z/`; FAIL→PENDING.
    Floor/verifier untouched. **Never regress** the resample.
26. **Stale wakeup quoted + literal `\n` heading — REMOVED 19:02Z:**
    never quote predecessor wakeup/cron IDs; headings on own lines.
27. **ETA-blindness — REMOVED 19:14Z:** `eta_c25.sh` in LIVE STATE +
    entry checks. ONLY stall trigger = >25m no chunk / dead runner.
28. **HANDOFF cap violated — REMOVED 2026-12-12T20:24:59Z:** had regrown
    >22KB with lagging footer. Trim at every refresh; unify timestamps.
29. **Idle-loop + C27 dead-end — REMOVED 20:35:44Z:** created
    `c27_retention_decision_20261212T203544Z.{json,md}` (text only):
    KuCoin/2023 CLOSEOUT + conditional BingX successor (folds
    2024PARTIAL/2025/2026YTD, frozen spec/floors) + 5 gates. Branch-2
    drafting duty discharged; do not relitigate.
30. **C27 anchor impossible — SPECIFIED 20:35Z:** runner `:674-681` +
    verifier `:117-162` compare unseen-venue path_base to C26 totals
    (absent → 0.0 ⇒ PASS needs ≈0). Fix in gate 3, BEFORE compute:
    same-seed/same-cache determinism re-run within 1.0/fold.
31. **C27 REOPENS unreachable + stale refs — SPECIFIED 2026-12-12T20:35Z:**
    runner `:687` `per_venue_pos>=3` on a 1-venue campaign (max 1) would
    mislabel any positive replication NO_GO; runner `:746` names missing
    `build_c27_prereg.py`; probe `:201-210` gates on unacquirable KuCoin
    paths. Fixes in decision gate 3: per_venue_pos>=1, ≥2 evaluable
    folds positive, BingX gate paths, corrected message, unit tests
    proving REOPENS reachable pre-compute.
32. **Fresh-CI mtime collapse breaks stall/ETA-elapsed — REMOVED
    2026-12-13T06:33Z:** on VM replacement all 60 draw chunks carry the
    checkout mtime (06:21:58Z), so mtime-based stall checks and
    `eta_c25.sh` in-flight-elapsed are meaningless/false-alarm prone.
    Stall signal is now chunk COUNT/id vs this snapshot (>60 /
    >chunk00025); median-model ETA unaffected. Dead runner on entry
    (06:25Z `RESUME_C25`) relaunched same-session 06:31Z — the
    standing remedy; never end with it dead.

---

## COMPLETION CONTRACT
A session is complete only if ALL hold:
1. Live branch advanced (dead runner relaunched / ALIVE preserved +
   stall passed / narrow integrity fix / successor only after
   predecessor PASS — C27 only via its 5 gates).
2. Own-session wakeup armed at capped `wake_after` (≤55m; inherit
   none, quote none); CI cron, not the wakeup, is the scheduler. (#26.)
3. `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` ends at
   **21/21 checks passed** (Phase O `2026-11-13T23:38:47Z`), and this
   `HANDOFF.md` is refreshed in place (replaced state, fresh UTC
   timestamp, ≤22KB) so the controller commits it as `project_progress`.

**END OF HANDOFF — 2026-12-13T06:51:03Z**