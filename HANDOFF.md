# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-14T11:23:10Z
**Priority (repo name):** decision-grade evidence the crash-rebound edge
(21h RSI<20 buys at next open, +9%/50h exits, rebound shorts after +9%
hedged with ETH — `research_state/strategy_spec.md`) is real or provably
underpowered on real OKX/Binance-UM/MEXC/Bitget data — not parameter
searches, not re-planning. Hyperliquid 283d is BLOCKED by API retention
(`probe_hyperliquid_blocker.py`; `verify_campaign_evidence.py`:
`mode: blocked`). Only path: pre-registered cascade
**C25→C26→C27→C28-A→C29-A→C30-A→C31-A→C32-A→C6** (explicit directions
PRESENT — re-checked 2026-12-14T11:23Z; no new campaign invented). C6
(C6-T1, `campaign_results_real_okx_multiyear`) COMPLETE — keep intact
for `verify_next_focus_campaign.py`.
**Bottlenecks #29–#32 stand** (C27 gates, only at C26 PASS); **#33–#51
removed/neutralized** (#45: block-buffered tee logs → `python -u` in all
run_c24–c32 wrappers; #46/#48: audit blind spots → probe now GLOBs
`scripts/*.sh`+`scripts/*.py` (#49 permanent fix, verified in probe
source this session); #49: duplicate `HANDOFF_NEXT_SESSION.md` DELETED,
sole handoff restored; #50: sole-handoff re-verified repo-wide this
session, stale snapshot replaced on explicit 10:59Z user direction +
cell change 11→10 (#40); #51: concurrent-session rewrite overwrote a
same-session refresh at 11:05Z — SINGLE-WRITER rule: re-read this file
immediately before writing, last writer re-probes+re-gates+re-audits in
its own session; glob bash-n 32/32 + py_compile 109/109 this session).
#52 stale snapshot (11:11Z, chunks=40, old log name) REMOVED 11:23Z
(explicit 11:18Z user direction fired #40; chunks 40→43 same session =
runner progressing; sole `HANDOFF.md` re-verified repo-wide; gate/audit
re-run nice'd this session; #29–#32 stay gated at C26 PASS, floors
unchanged — no early C27 work, no invented campaign).
C27 artifact: `c27_retention_decision_20261212T203544Z.{json,md}`
(KuCoin/2023 closed, conditional BingX successor, 5 gates, zero compute).
#25 fix intact (C24-style resampling; 9 ckpts quarantined; floor
unchanged; FAIL→PENDING). Do not relitigate; execute at C26 PASS.

**Single source of truth:** this `HANDOFF.md` only — sole `HANDOFF*.md`;
`README.md` points here; no `NEXT_SESSION_TASK.md` (deleted #39).
`research_state/*snapshot*` are data artifacts, NOT handoffs. Never
create another handoff or pointerize this file.
**Refresh REPLACING LIVE STATE — never append logs** (#21). Lines <140
chars, file <22KB (target ≤16KB). Entry probe decides; snapshot =
probe minute only. Never copy LIVE STATE numbers elsewhere.

---

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION
**Timestamp:** 2026-12-14T11:23:10Z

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
Current branch (probe 11:23:10Z): `NONE_RUNNER_ALIVE` — branch 2 shape
(runner computes; you probe+gate+readiness-audit+wakeup, #42/#43; #40/#41:
no probe-only rewrite while branch/verdict/cells unchanged and file
<55m old — explicit user direction + cell change are refresh triggers;
they fired 10:59Z + 11→10 cells (#50/#51 single-writer), and again
explicit 11:18Z direction (#52), hence this refresh).
Latest probe (11:23:10Z): RUNNER: ALIVE (persistent runner, tee log
`c25_run_20261214T100236Z.log`); ANCHOR: OK (C24 d15 EXACT 16/16);
STALL: NOT_STALLED_WORKERS_BUSY (workers_busy=4, newest chunk age=0m,
last_ckpt_age=42m); ACTION: NONE_RUNNER_ALIVE; C25 PENDING (10 cells
remaining, 46/56 real complete, 43 chunks: 43 perm/0 placebo).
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
- stale remote `fix/*20261030` branches; treating untracked runner
  chunks in `git status` as a blocker to delete/stage (output)
- resurrecting a second handoff file (e.g. `NEXT_SESSION_TASK.md`, #39)
- branch-2 shortcut: probe+gate+wakeup ONLY, skipping the #42/#43
  successor-readiness audit (bash -n durable+status scripts + py_compile
  C25→C32-A chain as printed by probe, C6 PASS + C26 PENDING re-runs,
  all nice'd read-only)
- ending without (a) launch-if-dead, (b) own wakeup at `wake_after`,
  (c) gate 21/21 checks passed, (d) #42/#43 audit done, (e) in-place
  refresh, fresh UTC, ≤22KB — unless #40 applies (unchanged branch-2
  verdict, file <55m old: no rewrite; (a)–(d) still mandatory)
- rewriting LIVE STATE numbers when probe ACTION+verdict and cell counts
  are unchanged from this snapshot and it is <55m old
  (#40/#41/#44: that churn is the inefficiency; re-probe is mandatory)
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

## LIVE STATE — single snapshot, re-derived 2026-12-14T11:23:10Z
(Probe 11:23:10Z: `NONE_RUNNER_ALIVE`, RUNNER ALIVE persistent (tee log
`c25_run_20261214T100236Z.log`); anchor OK EXACT 16/16 re-run this
session; gate **21/21 checks passed** nice'd this session; C6 PASS +
C26 PENDING re-run this session; #42/#43/#46/#48/#49/#50/#51/#52 audit:
glob bash-n 32/32 + py_compile 109/109 OK this session, `$PY -u` fix
verified in wrappers, glob fix verified in probe source; sole
`HANDOFF.md` re-verified repo-wide; single-writer re-read (md5
a0a36f75… unchanged) done immediately before this write); stall
`NOT_STALLED_WORKERS_BUSY` workers_busy=4 chunk age=0m
last_ckpt_age=42m; chunks=43 (43 perm/0 placebo), in-flight
cost_taker_funding_bitget_2025. ETA (`eta_c25.sh` 11:20Z —
re-run, never guess): median 14.8h →~2026-12-15T02:07Z ±30%,
~1.48h/cell, 46/56 real complete (#34: elapsed never a stall trigger).
Refresh trigger: explicit user direction 11:18Z (#40/#52; chunks
40→43 since 11:11Z snapshot proves runner progress, cells still 10).
Never kill on elapsed.)

- **C24: PASS** — d15 verdict on disk. No action.
- **C25: RUNNER ALIVE recomputing sub-floor funding cells**
  (`C25/C26 ACCEPTANCE: PENDING`, `real_cells_remaining=10`,
  `skipped_unavailable_funding=8`, `wake_after=55m`). Log:
  `research_state/c25_run_20261214T100236Z.log` (trust probe/ckpts, not
  log tail). 4 workers R. #25 fix
  intact; do NOT re-patch. Verdicts: cost_base + cost_taker current;
  cost_taker_funding STALE pre-fix (do not quote until arm complete
  + verifier PASS); cost_stress + CONSOLIDATED missing. Cells:
  cost_base 16/16, cost_taker 16/16, cost_taker_funding 14/16,
  cost_stress 8/16. Next: probe → branch → cheap checks → stall
  verdict → #42/#43 audit → refresh only on #40 trigger → wakeup → end.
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
2. **`NONE_RUNNER_ALIVE`** (current, probe 11:23:10Z): cheap checks only
   (anchor, eta, gate nice'd), stall verdict (#38), #42/#43 audit (probe
   prints exact commands), wakeup, end. No session compute/subagents.
   #40/#41: unchanged ACTION+verdict+cells and file <55m old ⇒ NO
   probe-only rewrite; refresh only on branch/verdict/cell change,
   integrity fix, explicit user direction, or age ≥55m. Re-probe always.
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
Removed: 1 sole-handoff. 2 runner+ckpts-only survival. 3 pacing
≤55m/CI cron. 4 runner bootstrap/resume. 5 probe agreement. 6 sub-floor
quarantine→recompute (#25). 7 ALIVE CPU contract. 8 C31 data done.
9 `bash -n` wiring audit. 10 stale `fix/*20261030` branches. 11
duplicate-runner guard. 12 churn=#7+stall. 13 dirty-tree false blocker.
14 entry-probe CPU. 15 `--jobs 4` cap. 16 snapshot=probe minute.
17 acquisition-block correction (#20). 18 `--direction` leak. 19
post-C26 dead-end. 20 KuCoin wall→#29. 21 bloat 40,374B, never append.
22 stall-blindness. 24 C27 probe FIXED+RUN (BingX ≥2024-06-15; Bybit
403; HTX invalid). 25 20k floor unreachable (tile+shuffle fix, 9 ckpts
quarantined). 26 stale wakeup. 27 ETA-blindness. 28 trim every refresh.
33 chunk-id baseline (→#36). 34 median ETA binding. 35 stale-baseline
churn. 36 any-stage stall count. 37 KuCoin gate→BingX-first. 39
duplicate handoff deleted. 41 probe/#40 contradiction REMOVED 23:06Z.
42 branch-2 free-exit REMOVED 23:06Z (#42 audit mandatory). 43 audit
blind spot REMOVED 01:21Z. 44 stale snapshot/size REMOVED 02:12Z
(fresh probe; BingX fetch = gate 2 at C26 PASS only, never early). 45
buffered tee logs REMOVED 02:24Z (`python -u` in run_c24–c32 wrappers;
proof: log mtime 23:39Z, workers busy 02:21Z). 46 audit blind to
run_c24/c25 wrappers REMOVED 02:24Z (bash-n 16/16: 9 durable+7 status).
47 audit blind to status_c24/c25 + entry scripts REMOVED 2026-12-14
(probe header #12). 48 audit blind to run_c25_okx_funding_durable.sh +
bootstrap_env.sh + evidence/gate2 scripts REMOVED 03:23Z, wrapper `-u`
added (bash-n 24/24, py_compile 23/23 this session). 49 duplicate
handoff deleted + probe audit → GLOB `scripts/*.sh`/`*.py` REMOVED
10:32Z (permanent #43/#46/#47/#48 fix; verified in probe source 11:11Z).
50 stale snapshot / sole-handoff re-verified REMOVED 11:11Z (10:59Z user
direction + cells 11→10 fired #40; only `HANDOFF.md` repo-wide).
51 concurrent-rewrite race REMOVED 11:11Z (11:05Z overwrite reverted a
refresh — single-writer: re-read file immediately before writing;
last writer re-probes + re-gates + re-audits in its own session).
52 stale snapshot REMOVED 11:23Z (11:11Z snapshot/log/chunk counts
superseded on explicit 11:18Z direction; chunks 40→43, ETA re-run,
sole-handoff + `-u` wrappers + glob audit re-verified this session).
Standing (at C26 PASS, never re-draft): 29 decision artifact (5 gates, folds above).
30 anchor spec (unseen venue →0.0). 31 REOPENS spec (`per_venue_pos>=3`
on 1 venue). 32 mtime collapse (→#36). 38 stall VERDICT. 40 churn rule.
42/43/46/47/48 audit every session.

---

## COMPLETION CONTRACT
1. Live branch advanced (dead runner relaunched / ALIVE+stall passed /
   narrow integrity fix / successor only after predecessor PASS, C27
   only via its 5 gates).
2. Own wakeup armed at capped `wake_after` (≤55m; inherit/quote none).
3. `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` ends at
   **21/21 checks passed** (Phase O `2026-11-13T23:38:47Z`), #42/#43/#46/#48 audit
   done, AND this file refreshed in place (fresh UTC, ≤22KB) — except
   #40 unchanged-branch-2 sessions <55m: no rewrite (probe+gate+audit+
   wakeup suffice; refresh on any #40 trigger).

**END OF HANDOFF — 2026-12-14T11:23:10Z**