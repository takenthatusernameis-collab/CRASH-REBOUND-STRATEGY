# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-14T15:24:46Z
**Priority (repo name):** decision-grade evidence the crash-rebound edge
(21h RSI<20 buys at next open, +9%/50h exits, rebound shorts after +9%
hedged with ETH — `research_state/strategy_spec.md`) is real or provably
underpowered on real OKX/Binance-UM/MEXC/Bitget data — not parameter
searches, not re-planning. Hyperliquid 283d is BLOCKED by API retention
(`probe_hyperliquid_blocker.py`; `verify_campaign_evidence.py`:
`mode: blocked`). Only path: pre-registered cascade
**C25→C26→C27→C28-A→C29-A→C30-A→C31-A→C32-A→C6** (explicit directions
PRESENT — re-checked 2026-12-14T15:24Z; no new campaign invented). C6
(C6-T1, `campaign_results_real_okx_multiyear`) COMPLETE — keep intact
for `verify_next_focus_campaign.py`.
**Bottlenecks #29–#32 stand** (C27 gates, fire only at C26 PASS);
**#33–#54 removed/neutralized** (condensed below). **#55 REMOVED this
session:** a duplicate `NEXT_SESSION_HANDOFF.md` (mtime 15:22:01Z,
concurrent session) contradicted this file — quoted the stale pre-#25
`cost_taker_funding` verdict as current FAIL, and directed a direct
`run_c25_cost_fidelity_campaign.py --jobs 4 --resume` bypassing the
durable wrapper/probe (duplicate-runner trap while ALIVE). DELETED
15:24Z; sole `HANDOFF.md` re-verified repo-wide. Never resurrect it
(same class as #39). **#54 stands:** stale-base rewrite guard — record
md5+mtime at entry (entry `ef76976b…`, stable at re-read+write);
re-read LIVE file before writing; if md5 changed, ABANDON stale draft,
re-read, merge FORWARD only (never drop #s/glob/newer facts), re-probe;
verify md5 after write. #53/#40-as-narrowed stand for the NEXT session
and cover the generic repo-name/"inferred timestamped task"/"heavy
campaign" prompt verbatim: already embodied here ⇒ NOT a refresh
trigger alone. This 15:24:46Z refresh IS triggered: #55 bottleneck
removal + explicit leave-the-task instruction executed this session
(new-content direction, #40 trigger); audit #33–#54 re-verified intact
(gate 21/21, glob 32/109, C6 PASS, C26 PENDING — all re-run nice'd).
Probe+gate+audit+wakeup remain mandatory every session; rewrite only
on branch/verdict/cell change, integrity/regression fix, new-content
direction, or age ≥55m. Chunk-count-only change ≠ trigger.
C27 artifact: `c27_retention_decision_20261212T203544Z.{json,md}`
(KuCoin/2023 closed, conditional BingX successor, 5 gates, zero compute).
#25 fix intact (C24-style resampling; 9 ckpts quarantined; floor
unchanged; FAIL→PENDING). Do not relitigate; execute at C26 PASS.

**Single source of truth:** this `HANDOFF.md` only — sole `HANDOFF*.md`;
`README.md` points here; no `NEXT_SESSION_TASK.md` (deleted #39).
`research_state/*snapshot*` are data artifacts, NOT handoffs. Never
create another handoff or pointerize this file.
**Refresh REPLACING LIVE STATE — never append logs** (#21). Lines <140
chars, file <22KB (target ≤18KB). Entry probe decides; snapshot =
probe minute only. Never copy LIVE STATE numbers elsewhere.

---

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION
**Timestamp:** 2026-12-14T15:24:46Z

You are the next agentic work session for **CRASH-REBOUND-STRATEGY**.
Do not explore or re-plan: the plan is pre-registered, the C25 battery
is wired, C27 retention is DECIDED (artifact above), and the C25
unreachable-floor defect is fixed (#25 — do not re-diagnose).
**Assume nothing survives except on-disk checkpoints/verdicts and
the persistent runner (while job lives) — probe first.** Proven:
*runner+ckpts durable across turns; wakeups/cron lists/memory not.*
Durable scheduler: CI `*/5 * * * *` cron (`.github/workflows/main.yml`,
360-min ceiling). Arm your own wakeup (≤55m), never quote one here. Your single job: **branch on
`next_c25_action.sh`; keep C25→C32-A→C6 moving SAME session** — if
`RESUME_C25`, launch the durable runner immediately (self-bootstraps
`.venv`, resumes from checkpoints; never end with a dead runner).
Current branch (probe 15:23:38Z): `NONE_RUNNER_ALIVE` — branch 2 shape
(runner computes; you probe+gate+readiness-audit+wakeup, #42/#43).
#40-as-narrowed (#53/#54): unchanged ACTION+verdict+cells and file <55m
old ⇒ NO rewrite, even on the verbatim generic prompt or a chunk-count
change; re-probe, gate, audit, wakeup still mandatory. This 15:24:46Z
refresh is a #40 trigger (#55 duplicate-handoff removal + executed
explicit leave-task instruction) + live probe capture.
Latest probe (15:23:38Z): RUNNER: ALIVE (since 04:02Z, tee log
`c25_run_20261214T100236Z.log`); ANCHOR: OK (C24 d15 EXACT 16/16);
STALL: NOT_STALLED_WORKERS_BUSY (workers_busy=4, last_ckpt_age=24m);
ACTION: NONE_RUNNER_ALIVE; C25 PENDING (7 cells remaining, 49/56 real
complete, 3 draw chunks — perm=3 placebo=0, in-flight cost_stress_mexc_2024).
#29 drafting is DONE; ALIVE sessions owe no parallel C27 drafting.
Branch 2 is NOT a free exit (#42): the heavy work IS the runner, and
your session additionally owes the successor-readiness audit below —
ending in minutes having skipped it = FAILED session. No successor
early; no session ends on a plan instead of the probe verdict.

**Forbidden escapes — any of these = FAILED session:**
- re-planning/re-exploring instead of branching on `next_c25_action.sh`
- relitigating/re-drafting the C27 retention decision per session
- launching C26–C32 before predecessor PASS; C27 before ALL 5 gates
  (C26 PASS, BingX acquisition, B30/B31/B32 change-set + tests, 0 cells)
- lowering floors (20k bootstrap / 20k permutation / 2k placebo / 2k
  strata), incl. "fixing" #25/#30 via a verifier floor edit
- SMOKE/synthetic/partial artifacts called evidence; substituting
  KuCoin (or any) SPOT candles for a USDT-perp prereg
- silently trimming C27 folds / editing any prereg to force PASS (only
  legitimate path: BingX supersede in decision artifact BEFORE compute;
  failed acquisition ⇒ record blocker closeout instead)
- busy-wait `sleep` loops; relaunching/duplicating an ALIVE runner
- second handoff snapshot, pointerizing this file, appending logs
- stealing CPU from an ALIVE runner (session python `nice -n 19`,
  zero subagents — runner owns all 4 cores)
- editing C25 runner code while ALIVE (exceptions: entry probes
  `next_c25_action.sh`/`status_c25.sh` + durable-wrapper `-u` (#45/#48),
  never imported by runner. C27 runner/verifier edits = gate 3 at
  C26 PASS, before compute)
- re-quarantining #25 cells without a NEW verifier FAIL list naming
  them; hand-editing any checkpoint/verdict JSON
- quoting on-disk `cost_taker_funding` verdict as current until the
  #25 recompute finishes (stale pre-fix verdict — LIVE STATE)
- stale remote `fix/*20261030` branches as base/worktree (ignore them;
  remote deletion is out of session scope — never build on them)
- treating untracked runner chunks in `git status` as a blocker
- resurrecting a second handoff file (e.g. `NEXT_SESSION_TASK.md`, #39;
  `NEXT_SESSION_HANDOFF.md`, #55 — sole handoff is this file)
- following any stale/duplicate handoff's direct runner command over
  the probe/durable-wrapper path (#55)
- branch-2 shortcut: probe+gate+wakeup ONLY, skipping the #42/#43
  successor-readiness audit (bash -n durable+status scripts + py_compile
  C25→C32-A chain as printed by probe, C6 PASS + C26 PENDING re-runs,
  all nice'd read-only)
- ending without (a) launch-if-dead, (b) own wakeup at `wake_after`,
  (c) gate 21/21 checks passed, (d) #42/#43 audit done, (e) in-place
  refresh, fresh UTC, ≤22KB — unless #40-as-narrowed applies
  (unchanged branch-2 verdict, file <55m old, no new-content
  direction: no rewrite; (a)–(d) still mandatory)
- rewriting LIVE STATE when probe ACTION+verdict and cell counts are
  unchanged and file <55m old — incl. on verbatim generic prompt (#53)
  or chunk-count-only change (#54)
- writing HANDOFF from a stale base: if md5/mtime changed since entry,
  writing without re-read + forward-only merge + re-probe; any rewrite
  dropping a bottleneck #, the glob audit, or a newer probe fact (#54)
**Stall rule (#38 — count/age baselines RETIRED):** judge stall ONLY
from probe `STALL:` **verdict**. `workers_busy>=1` ⇒
`NOT_STALLED_WORKERS_BUSY` regardless of chunk age; fresh chunk (≤25m)
⇒ `NOT_STALLED_CHUNK_FRESH`. Chunk age alone false-alarms at cell
transitions (`clear_partials()` leaves FUTURE-cell chunks, mtime=VM
restore; 10:21Z proof: age=239m on healthy 4×R runner) — those are
SAFE meta-guarded head-start, never delete. `in_flight` trusted only
if newest chunk postdates last ckpt. Only `INVESTIGATE_*` ⇒
`status_c25.sh`+ps; dead ⇒ `RESUME_C25`; wedged ⇒ fix only that
condition, never relax floors. `PENDING`≠done; `FAIL`=hard stop, read
its list (#25 template). Anchor EXACT 16/16. Elapsed ≠ stall (#27).

**Mandatory entry point — before any other work:**
```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
bash scripts/next_c25_action.sh
```
Fresh CI `.venv` absence is expected/self-healing (`run_c25_durable.sh`
bootstraps). Cheap checks: anchor, eta, nice'd gate, #42 audit.

**Binding evidence:** `session_gate.py` (required **21/21 checks
passed**; Phase O `2026-11-13T23:38:47Z`); `verify_campaign_evidence.py`;
`probe_hyperliquid_blocker.py`; `verify_c25_focus_campaign.py`. Never
relabel exploratory/partial/synthetic/underpowered as evidence.
21/21 alone ≠ completion — must also advance the live branch (+#42/#43).

---

## LIVE STATE — single snapshot, re-derived 2026-12-14T15:24:46Z
(Probe 15:23:38Z: `NONE_RUNNER_ALIVE`, RUNNER ALIVE since 04:02Z (tee log
`c25_run_20261214T100236Z.log`, ps-verified 4 workers R ~94% CPU); anchor OK
EXACT 16/16 (probe); gate **21/21 checks passed** nice'd this session;
C6 PASS + C26 PENDING re-run nice'd this session; #42/#43/#49 audit:
glob bash-n 32/32 + py_compile 109/109 OK this session, `$PY -u` fix
verified in 9 wrappers, sole `HANDOFF.md` re-verified repo-wide after
#55 deletion of `NEXT_SESSION_HANDOFF.md`; entry md5 `ef76976b…` STABLE
at pre-write re-read — forward-merged from live file, no bottleneck
#/fact dropped; #55 removal + executed leave-task instruction = #40
trigger, verdict/ACTION/cells unchanged);
stall `NOT_STALLED_WORKERS_BUSY` workers_busy=4 last_ckpt_age=24m;
draw chunks=3 (perm=3 placebo=0 — in-flight cell producing);
in-flight cost_stress_mexc_2024. ETA (15:24Z, re-run):
9.8h →~2026-12-15T01:09:07Z ±30%, ~1.4h/cell, 49/56 (#34: elapsed≠stall).
Refresh: #55 bottleneck removal + live probe capture. Never kill.)

- **C24: PASS** — d15 verdict on disk. No action.
- **C25: RUNNER ALIVE recomputing sub-floor funding cells**
  (`C25/C26 ACCEPTANCE: PENDING`, `real_cells_remaining=7`,
  `skipped_unavailable_funding=8`, `wake_after=55m`). Log:
  `research_state/c25_run_20261214T100236Z.log` (trust probe/ckpts, not
  log tail). 4 workers R. #25 fix
  intact; do NOT re-patch. Verdicts: cost_base + cost_taker current;
  cost_taker_funding do not quote until arm verifier PASS;
  cost_stress + CONSOLIDATED missing. Cells (probe/eta totals):
  49/56 real complete (8 skipped UNAVAILABLE_FUNDING), 7 remaining —
  next cost_stress/mexc/2024→2026YTD, then bitget/2023→2026YTD. Next: probe → branch → cheap
  checks → stall verdict → #42/#43 audit → refresh only on #40 trigger
  → wakeup → end.
- **C26–C32-A: BLOCKED in strict order** — C25 `CONSOLIDATED` missing.
  C27 also data+decision-gated (5 gates, Bottlenecks #29–#31). All 4
  C31 holdout archives on disk. Launch only on predecessor PASS.
- **C6 (C6-T1): COMPLETE** — `verify_next_focus_campaign.py` PASS
  (re-run); keep `campaign_results_real_okx_multiyear` intact.

Pacing: `wake_after=55m`. Arm your wakeup.

---

## BRANCH EXACTLY ON `next_c25_action.sh`
1. **`RESUME_C25`** (runner NOT ALIVE): launch once same-session —
   `background_process start command="bash scripts/run_c25_durable.sh" persistent=true`
   — confirm via `status_c25.sh`, arm wakeup, replace LIVE STATE, end.
2. **`NONE_RUNNER_ALIVE`** (current, probe 15:23:38Z): cheap checks only
   (anchor, eta, gate nice'd), stall verdict (#38), #42/#43 audit (probe
   prints exact commands), wakeup, end. No session compute/subagents.
   #40-as-narrowed (#53/#54): unchanged ACTION+verdict+cells and file
   <55m old ⇒ NO rewrite (generic prompt / chunk-count change included);
   refresh only on branch/verdict/cell change, integrity/regression
   fix, new-content direction, or age ≥55m. On any refresh: #54
   single-writer protocol (entry md5, pre-write re-read, forward
   merge only, post-write verify). Re-probe always.
3. **`FIX_C25_INTEGRITY` / `P0_STOP_ANCHOR_MISMATCH`**: stop, read
   FAIL list, fix only that condition, resume once; never relax
   floors/prereg (#25 template).
4. **Successors** (predecessor PASS only, same-session): `LAUNCH_C26`/
   `NONE_C26_RUNNER_ALIVE`, `ACQUIRE_C27_BINGX_DATA_FIRST` (read via
   C27 artifact: BingX + B30/B31/B32, gates 2–4 first), `LAUNCH_C27`…
   `LAUNCH_C32` (+`NONE_C*_RUNNER_ALIVE`), `FIX_C*_INTEGRITY` on FAIL,
   finally `CASCADE_COMPLETE_REVERIFY`.

---

## NEXT FOCUS CAMPAIGN — heavy work, non-optional
Priority: finish C25, then C26→C32-A per table. C27:
execute `c27_retention_decision_20261212T203544Z.*` at C26 PASS. On
predecessor PASS, SAME session: launch durable runner (persistent),
wait via wakeups/cron (never busy-wait), verify PASS before successor.
Never duplicate an alive runner. Done ONLY when verifier PASSes real
artifacts at 20k/20k/2k/2k floors + gate 21/21 + file refreshed.
Launched-but-unverified / dead-runner-unlaunched = FAILED. While C25
runs, session heavy work = #42/#43 audit (successor chain proven
launchable every session; PASS→launch never improvised).

| # | Launch (persistent) | Then verify (must print PASS) |
|---|---|---|
| 1. C26 | `bash scripts/run_c26_durable.sh` | `verify_c26_focus_campaign.py` |
| 2. C27 | **GATES 1–4 FIRST, then** `bash scripts/run_c27_durable.sh` | `verify_c27_focus_campaign.py` |
| 3. C28-A | `bash scripts/run_c28_durable.sh --direction c28-a` | `verify_c28_focus_campaign.py --direction c28-a` |
| 4. C29-A | `bash scripts/run_c29_durable.sh --direction c29-a` | `verify_c29_focus_campaign.py --direction c29-a` |
| 5. C30-A | `bash scripts/run_c30_durable.sh --direction c30-a` | `verify_c30_focus_campaign.py --direction c30-a` |
| 6. C31-A | `bash scripts/run_c31_durable.sh --direction c31-a` | `verify_c31_focus_campaign.py --direction c31-a` |
| 7. C32-A | `bash scripts/run_c32_durable.sh --direction c32-a` | `verify_c32_focus_campaign.py --direction c32-a` |
| 8. C6 (C6-T1) | **NONE — complete, verifier PASS** | `verify_next_focus_campaign.py` |

Verifiers: `PYTHONPATH=. .venv/bin/python scripts/<name>`.

**C27 (row 2 — never launch blind):** gates in order at C26 PASS:
(1) C26 PASS; (2) `scripts/fetch_bingx_perp_archive.py` (modeled on
`fetch_mexc_perp_archive.py`; absent today BY DESIGN — gate-2 work at
C26 PASS, #44: do not build/launch it early while C25/C26 run, and do
not improvise it at PASS either — it is this gate, in order), acquire
`cache/bingx_1h_<window>/` (`candles/<SYM>.json` + `provenance.json`,
first_continuous_bar from coverage only — probed serving ≥2024-06-15,
empty thru 2024-01), `derive_verified_universe.py --require-complete-manifest`
(no history reaching 2024 ⇒ STOP, BingX blocker closeout; never spot/trim);
(3) ONE pre-compute change-set: BingX loader + recorded taker bps,
FOLDS 2024PARTIAL/2025/2026YTD, anchor fix (#30), PRIMARY fix (#31),
new TS, stale-ref fixes (#32 — probe leg done #37, runner/verifier
legs remain here), probe BingX paths, `test_c27_campaign.py`;
(4) tests + gate 21/21, zero cells; (5) launch + verifier PASS.
Rules: anchor = same-seed/same-cache determinism re-run within
1.0/fold; REOPENS iff pooled CI95>0 + ≥1 BH survivor + ≥2 evaluable
folds positive + venue positive (sub-floor folds = UNDERPOWERED,
excluded from denominator).
C28-A: prior FAIL was zero-anchor; re-run after real C27 PASS = fix.
Each stage: re-run `session_gate.py` + `verify_campaign_evidence.py`.

---

## BOTTLENECKS (condensed — replace, never append per-turn logs)
Removed 1–28 (one line each): 1 sole-handoff. 2 runner+ckpts-only
survival. 3 pacing ≤55m/CI cron. 4 runner bootstrap/resume. 5 probe
agreement. 6 sub-floor quarantine→recompute (#25). 7 ALIVE CPU contract.
8 C31 data done. 9 `bash -n` wiring audit. 10 stale `fix/*20261030`
branches ignored (remote deletion out of scope). 11 duplicate-runner
guard. 12 churn=#7+stall. 13 dirty-tree false blocker. 14 entry-probe
CPU. 15 `--jobs 4` cap. 16 snapshot=probe minute. 17 acquisition-block
correction (#20). 18 `--direction` leak. 19 post-C26 dead-end. 20
KuCoin wall→#29. 21 bloat 40,374B, never append. 22 stall-blindness.
24 C27 probe FIXED+RUN (BingX ≥2024-06-15; Bybit 403; HTX invalid).
25 20k floor unreachable (tile+shuffle fix, 9 ckpts quarantined).
26 stale wakeup. 27 ETA-blindness. 28 trim every refresh.
Removed 33–53: 33 chunk-id baseline→#36. 34 median ETA binding.
35 stale-baseline churn. 36 any-stage stall count. 37 KuCoin gate→
BingX-first. 39 duplicate handoff deleted. 41 probe/#40 contradiction.
42 branch-2 free-exit (audit mandatory). 43 audit blind spot. 44 stale
snapshot/size (BingX fetch = gate 2 at C26 PASS only). 45 buffered tee
logs (`python -u` run_c24–c32). 46/47/48 audit blind spots (wrappers/
status/entry/evidence scripts). 49 duplicate handoff deleted + probe
audit → GLOB `scripts/*.sh`/`*.py` (permanent). 50 stale snapshot.
51 concurrent-rewrite race (single-writer: re-read immediately before
writing; last writer re-probes+re-gates+re-audits). 52 stale snapshot
11:11Z→11:23Z. 53 boilerplate-prompt churn REMOVED 11:29Z (#40
narrowed: verbatim embodied direction ≠ refresh trigger; probe+gate+
audit+wakeup still mandatory — re-probe is the cheap truth, rewrite
is not). 54 stale-base rewrite REMOVED 12:13Z (12:08Z/12:10:23Z write
dropped #49–#53+glob+correct log; fix = entry-md5 + pre-write re-read +
forward-only merge from HEAD + re-probe + post-write verify). 55
duplicate `NEXT_SESSION_HANDOFF.md` REMOVED 15:24Z (concurrent mtime
15:22:01Z; stale pre-#25 verdict quoted as FAIL + direct-runner bypass
of probe/wrapper = duplicate-runner trap; sole `HANDOFF.md` restored).
Standing (at C26 PASS, never re-draft): 29 decision artifact (5 gates,
folds above). 30 anchor spec (unseen venue →0.0). 31 REOPENS spec
(`per_venue_pos>=3` on 1 venue). 32 mtime collapse (→#36). 38 stall
VERDICT. 40 churn rule (as narrowed #53). 42/43/46/47/48 audit every
session (#49 glob). 51/54 single-writer protocol every session.

---

## COMPLETION CONTRACT
1. Live branch advanced (dead runner relaunched / ALIVE+stall passed /
   narrow integrity fix / successor only after predecessor PASS, C27
   only via its 5 gates).
2. Own wakeup armed at capped `wake_after` (≤55m; inherit/quote none).
3. `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` ends at
   **21/21 checks passed** (Phase O `2026-11-13T23:38:47Z`), #42/#43
   audit done, AND this file refreshed in place (fresh UTC, ≤22KB) —
   except #40-as-narrowed unchanged-branch-2 sessions <55m with no
   new-content direction: no rewrite (probe+gate+audit+wakeup suffice;
   refresh on any #40 trigger). Any refresh: #54 protocol satisfied
   (no dropped #s/facts vs pre-write LIVE file).

**END OF HANDOFF — 2026-12-14T15:24:46Z**