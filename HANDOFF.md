# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-13T22:54:40Z
**Priority (repo name):** decision-grade evidence the crash-rebound edge
(21h RSI<20 buys at next open, +9%/50h exits, rebound shorts after +9%
hedged with ETH — `research_state/strategy_spec.md`) is real or provably
underpowered on real OKX/Binance-UM/MEXC/Bitget data — not parameter
searches, not re-planning. Hyperliquid 283d is BLOCKED by API retention
(`probe_hyperliquid_blocker.py`; `verify_campaign_evidence.py`:
`mode: blocked`). Only path: pre-registered cascade
**C25→C26→C27→C28-A→C29-A→C30-A→C31-A→C32-A→C6** (directions present;
no new campaign invented). C6 (C6-T1, `campaign_results_real_okx_multiyear`)
COMPLETE — keep those references intact for `verify_next_focus_campaign.py`.
**Bottlenecks #29–#32 stand** (C27 gates, only at C26 PASS); **#33–#40
removed** (#40 this refresh: branch-2 session-churn rewrite loop — dozens
of checkpoint commits rewriting LIVE STATE numbers stale within ~15m,
#35. Unchanged-verdict branch-2 sessions <55m from this timestamp owe
probe+gate+wakeup only, no rewrite; see Branch 2 / Contract #3).
C27 artifact: `c27_retention_decision_20261212T203544Z.{json,md}`
(KuCoin/2023 closed, conditional BingX successor, 5 gates, zero compute).
#25 fix intact (C24-style resampling; 9 ckpts quarantined; floor
unchanged; FAIL→PENDING). Do not relitigate; execute at C26 PASS.

**Single source of truth:** this `HANDOFF.md` only — sole `HANDOFF*.md`;
`README.md` points here; no `NEXT_SESSION_TASK.md` (deleted #39).
`research_state/*snapshot*` are data artifacts, NOT handoffs. Never
create another handoff or pointerize this file.
**Refresh REPLACING LIVE STATE — never append logs** (#21). Lines <140
chars, file <22KB (target ≤16KB). Never copy LIVE STATE numbers
elsewhere — re-probe. Entry probe decides; snapshot = probe minute only.

---

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION
**Timestamp:** 2026-12-13T22:54:40Z

You are the next agentic work session for **CRASH-REBOUND-STRATEGY**.
Do not explore or re-plan: the plan is pre-registered, the C25 battery
is wired, C27 retention is DECIDED (artifact above), and the C25
unreachable-floor defect is fixed (#25 — do not re-diagnose).
**Assume nothing survives except on-disk checkpoints/verdicts and
(while the job lives) the persistent runner — probe first.** Proven:
*persistent runners survive turns while their job/VM lives; on-disk
checkpoints/verdicts are the durable resume source; wakeups, cron
lists, in-memory state are not.* Durable scheduler: CI `*/5 * * * *`
cron in `.github/workflows/main.yml` (`kilo-repository`,
`cancel-in-progress: false`, 360-min ceiling). Arm your own wakeup
(≤55m), never quote one from this file. Your single job: **branch on
`next_c25_action.sh`; keep C25→C32-A→C6 moving SAME session** — if
`RESUME_C25`, launch the durable runner immediately (self-bootstraps
`.venv`, resumes from checkpoints; never end with a dead runner).
Current branch (probe 22:53:47Z): `NONE_RUNNER_ALIVE` — branch 2 shape
(cheap checks, stall verdict, gate, armed wakeup, end; #40: no rewrite
while branch/verdict/cells unchanged and this file <55m old).
Latest probe (22:53:47Z): RUNNER: ALIVE (persistent runner since 22:03Z);
ANCHOR: OK (C24 d15 EXACT 16/16); STALL: NOT_STALLED_WORKERS_BUSY
(workers_busy=4, newest chunk age=3m, last_ckpt_age=51m); ACTION:
NONE_RUNNER_ALIVE; C25 PENDING (15 real cells remaining, 58 perm chunks).
#29 drafting is DONE; ALIVE sessions owe no parallel C27 drafting.
Ending in minutes with only a refresh is legitimate ONLY in branch 2
with stall passed — the heavy work IS the runner. No successor early;
no session ends on a plan instead of the probe verdict.

**Forbidden escapes — any of these = FAILED session:**
- re-planning/re-exploring instead of branching on `next_c25_action.sh`
- relitigating/re-drafting the C27 retention decision per session
- launching C26–C32 before predecessor PASS; C27 before ALL 5 gates
  (C26 PASS, BingX acquisition, B30/B31/B32 change-set + tests, 0 cells)
- lowering floors (20k bootstrap / 20k permutation / 2k placebo / 2k
  strata), incl. "fixing" #25/#30 via a verifier floor edit
- SMOKE/synthetic/partial artifacts called evidence; substituting
  KuCoin (or any) SPOT candles for a USDT-perp prereg
- silently trimming C27 folds / editing any prereg to force PASS (the
  BingX supersede in the decision artifact, BEFORE compute with
  retention evidence, is the only legitimate path; failed BingX
  acquisition ⇒ record blocker closeout instead)
- busy-wait `sleep` loops; relaunching/duplicating an ALIVE runner
- second handoff snapshot, pointerizing this file, appending logs
- stealing CPU from an ALIVE runner (session python `nice -n 19`,
  zero subagents — runner owns all 4 cores)
- editing C25 runner code while ALIVE (exception: entry probes
  `next_c25_action.sh`/`status_c25.sh`, never imported by runner.
  C27 runner/verifier edits = gate 3 at C26 PASS, before compute)
- re-quarantining #25 cells without a NEW verifier FAIL list naming
  them; hand-editing any checkpoint/verdict JSON
- quoting on-disk `cost_taker_funding` verdict as current until the
  #25 recompute finishes (stale pre-fix verdict — LIVE STATE)
- stale remote `fix/*20261030` branches; treating untracked runner
  chunks in `git status` as a blocker to delete/stage (output)
- resurrecting a second handoff file (e.g. `NEXT_SESSION_TASK.md`, #39)
- ending without (a) launch-if-dead, (b) own wakeup at `wake_after`,
  (c) gate 21/21 checks passed, (d) in-place refresh, fresh UTC, ≤22KB
  — unless #40 applies (unchanged branch-2 verdict, file <55m old:
  probe+gate+wakeup only, no churn rewrite)
- rewriting LIVE STATE numbers when probe ACTION+STALL verdict and cell
  counts are unchanged from this snapshot and it is <55m old (#40:
  that churn is the inefficiency; re-probe is always mandatory anyway)
**Stall rule (#38 — count AND age baselines RETIRED):** judge stall
ONLY from the probe `STALL:` **verdict**. `workers_busy>=1` (R-state
campaign workers) ⇒ `NOT_STALLED_WORKERS_BUSY` regardless of chunk
age; fresh chunk (≤25m) ⇒ `NOT_STALLED_CHUNK_FRESH`. Chunk age alone
false-alarms at cell transitions: `clear_partials()` deletes the
finished cell's chunks, so the newest survivor is a FUTURE cell's
leftover (mtime = VM restore; 10:21Z proof: age=239m + wrong
in_flight on a healthy 4-worker R runner). Those leftovers are SAFE
head-start (`draw_checkpoint` meta-guard + deterministic reuse) —
never delete. Probe `in_flight` is trusted only when the newest chunk
postdates the last cell ckpt. Only `verdict=INVESTIGATE_*` ⇒
`status_c25.sh`, ps+CPU; dead ⇒ `RESUME_C25`; wedged ⇒ fix only that
exact condition, never relax floors. `PENDING` ≠ done; `FAIL` = hard
stop, read its list first (#25 template). C24 d15 anchor EXACT 16/16.
Elapsed cell time alone is NEVER a stall trigger (#27).

**Mandatory entry point — before any other work:**
```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
bash scripts/next_c25_action.sh
```
Fresh CI `.venv` absence is expected/self-healing (`run_c25_durable.sh`
bootstraps). Cheap checks: `bootstrap_env.sh`, `check_c25_anchor.sh`,
`eta_c25.sh`, nice'd `session_gate.py`.

**Binding evidence:** `session_gate.py` (required **21/21 checks
passed**; Phase O `2026-11-13T23:38:47Z`); `verify_campaign_evidence.py`;
`probe_hyperliquid_blocker.py`; `verify_c25_focus_campaign.py`. Never
relabel exploratory/partial/synthetic/underpowered as evidence.
21/21 alone ≠ completion — must also advance the live branch.

---

## LIVE STATE — single snapshot, re-derived 2026-12-13T22:54:40Z
(Probes 22:53–22:54Z: entry `NONE_RUNNER_ALIVE` (RUNNER: ALIVE,
4 workers R, parent since 22:03Z); anchor OK (C24 d15 EXACT 16/16);
gate 21/21 nice'd; C25 PENDING (15 real cells remaining); C6 PASS
re-run (`verify_next_focus_campaign.py`); stall verdict:
`NOT_STALLED_WORKERS_BUSY`, workers_busy=4, newest perm chunk
(cost_taker_funding/binance_um/2025) age=3m, last_ckpt_age=51m.
Chunks=58 perm (placebo=0): leftover chunks are meta-guarded safe
head-start — never delete. ETA (`eta_c25.sh` 22:53:54Z — re-run,
never guess): median 24.3h →~2026-12-14T23:09:39Z ±30%; per-cell
~1.62h; in-flight elapsed 0.86h (#34: median binding, never a stall
trigger). In-flight: cost_taker_funding/binance_um/2025 (perm).
Never kill on elapsed.)

- **C24: PASS** — d15 verdict on disk. No action.
- **C25: RUNNER ALIVE recomputing sub-floor funding cells**
  (`C25/C26 ACCEPTANCE: PENDING`, `real_cells_remaining=15`,
  `skipped_unavailable_funding=8`, `wake_after=55m`). Log:
  `research_state/c25_run_20261213T220338Z.log` (block-buffered —
  trust probe/ckpts, not log tail). 4 workers R. #25 fix intact;
  do NOT re-patch. Verdicts: cost_base + cost_taker current;
  cost_taker_funding STALE pre-fix (do not quote until arm complete
  + verifier PASS); cost_stress + CONSOLIDATED missing. Cells:
  cost_base 16/16, cost_taker 16/16, cost_taker_funding 9/16,
  cost_stress 8/16. Next: probe → branch → cheap checks → stall
  verdict → refresh snapshot only on #40 triggers → arm wakeup → end.
- **C26–C32-A: BLOCKED in strict order** — C25 `CONSOLIDATED` missing.
  C27 also data+decision-gated (5 gates, Bottlenecks #29–#31). All 4
  C31 holdout archives on disk. Launch only on predecessor PASS.
- **C6 (C6-T1): COMPLETE** — `verify_next_focus_campaign.py` PASS
  (re-run); keep `campaign_results_real_okx_multiyear` intact.

Pacing: `wake_after=55m` (≤55m cap, 360-min ceiling). Runner rewrites
under `research_state/` are output, not a blocker. Arm your own
wakeup; CI `*/5` cron + successors are the durable scheduler.

---

## BRANCH EXACTLY ON `next_c25_action.sh`
1. **`RESUME_C25`** (runner NOT ALIVE): launch once same-session —
   `background_process start command="bash scripts/run_c25_durable.sh" persistent=true`
   — confirm via `status_c25.sh`, arm wakeup, replace LIVE STATE, end.
2. **`NONE_RUNNER_ALIVE`** (current, probe 22:53:47Z): cheap checks only
   (anchor, eta, gate nice'd), stall check via `STALL:` verdict
   (#38: busy workers ⇒ proceed), wakeup, end. No session compute/
   subagents — heavy work IS runner. #40 anti-churn: if ACTION+verdict+
   cells unchanged from LIVE STATE and this file <55m old, do NOT
   rewrite it (gate `durable_handoff` checks tokens, not freshness);
   refresh only on branch/verdict/cell change, integrity fix, or age
   ≥55m. Re-probe every session regardless — numbers here are history.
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
Priority: finish C25 recompute (15 cells), then C26→C32-A per table.
C27: execute `c27_retention_decision_20261212T203544Z.*` at C26 PASS.
On predecessor PASS, SAME session: launch durable runner (persistent),
wait via wakeups/cron sessions (never busy-wait), run verifier,
require PASS before successor. Never duplicate an alive runner. Stage
done ONLY when verifier PASSes real artifacts at 20k/20k/2k/2k floors,
gate still reads 21/21 checks passed, file refreshed same-session.
Launched-but-unverified or dead-runner-unlaunched = FAILED session.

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
`fetch_mexc_perp_archive.py`), acquire `cache/bingx_1h_<window>/`
(`candles/<SYM>.json` + `provenance.json`, first_continuous_bar from
coverage only — probed serving ≥2024-06-15, empty thru 2024-01),
`derive_verified_universe.py --require-complete-manifest` (no history
reaching 2024 ⇒ STOP, BingX blocker closeout; never spot/trim);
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
1 Handoff sprawl clean (sole file, README→here). 2 Survival split:
runner+checkpoints only durable across turns in a job. 3 Pacing
FIXED (≤55m; CI cron durable). 4 Runner self-bootstrap/resume FIXED.
5 Probe agreement FIXED. 6 Sub-floor ckpts quarantined→recompute (#25).
7 CPU contract while ALIVE (probe→anchor→eta→gate→stall→wakeup→end).
8 C31 data done. 9 Wiring audited (`bash -n` clean). 10 Stale
`fix/*20261030` off-cascade. 11 Duplicate-runner guard (`runner_alive.sh`).
12 Sequential churn named = #7 + mandatory stall check. 13 Dirty-tree
false blocker removed (chunks = output). 14 Entry-probe CPU FIXED.
15 Oversubscription absent (`--jobs 4`/4 cores). 16 Snapshot = probe
minute only. 17 "No acquisition blocks cascade" corrected (#20).
18 C28–C32 `--direction` leak FIXED. 19 Post-C26 probe dead-end FIXED.
20 C27 KuCoin retention wall (no 2023 perp) → decision #29. 21 Handoff
bloat removed (40,374B); **never append**. 22 Stall-blindness removed.
24 C27 futures probe FIXED+RUN (`_BLOCKED_NO_2023_PERP`, viable=[];
BingX ≥2024-06-15; Bybit 403; HTX invalid) — never regress. 25 C25
20k floor unreachable REMOVED (non-resampling null capped ≤19999;
C24-style tile+shuffle fix, 9 ckpts quarantined, floor untouched).
26 Stale wakeup/literal-`\n` removed. 27 ETA-blindness removed
(stall = >25m no chunk / dead runner ONLY). 28 Handoff cap regrowth
removed — trim every refresh. 29 C27 dead-end REMOVED: decision
artifact (KuCoin closeout + conditional BingX, folds
2024PARTIAL/2025/2026YTD, 5 gates); done, never re-draft. 30 C27
anchor impossible SPECIFIED (unseen venue vs C26 totals → 0.0; gate-3
determinism fix). 31 REOPENS unreachable + stale refs SPECIFIED
(`per_venue_pos>=3` on 1 venue; gate-3 fixes). 32 Fresh-CI mtime
collapse REMOVED (stall = chunk COUNT >74@09:30Z — SUPERSEDED by #36).
33 Per-cell chunk-id baseline REMOVED (ids reset; count only —
superseded by #36). 34 Near-cap + elapsed-inflated conservative ETA
removed (median binding). 35 Stale-baseline churn REMOVED 09:30Z:
prior snapshot false in ~15m; refresh = re-probe + replace.
36 Perm-only stall count REMOVED 10:04Z: both entry probes now count
perm+placebo, report newest ANY-stage chunk + same-VM age (`STALL:`
line); count baselines in handoff retired (placebo freeze +
`clear_partials()` deletion made them false-stall a healthy runner).
37 Probe C27 KuCoin gate REMOVED 10:04Z (B32 probe leg): C26-PASS
branch is now `ACQUIRE_C27_BINGX_DATA_FIRST` executing decision
gates 1–4; NONE-branch wakeup wording aligned to mandatory. Runner/
verifier B30/B31/B32 legs remain gate-3 at C26 PASS — not ALIVE work.
38 Stall/in-flight transition false alarm REMOVED 10:35Z: both entry
probes emit a stall VERDICT (worker busyness + last-ckpt age + chunk
age); in_flight trusted only if newest chunk postdates last ckpt.
Proof: 10:21Z age=239m + wrong cell on healthy 4-worker runner.
Leftover chunks (34, cost_stress/mexc/2023) are meta-guarded safe
head-start — never delete, never stall-judge by their mtime.
39 Duplicate-handoff REMOVED 22:14Z: `NEXT_SESSION_TASK.md` (stale
10:51Z snapshot: 30–60m ETA vs median 24.3h, `sleep`-poll loop,
nonexistent `run_cXX_campaign.py`/`python3` cmds, C28-b/c scope)
deleted; sole durable handoff is this file, README→here. Never
recreate a second handoff; gate `durable_handoff` enforces tokens.
40 Branch-2 churn REMOVED 22:54Z: every cron-spawned session rewrote
LIVE STATE (dozens of checkpoint commits; numbers stale in ~15m, #35)
while the runner did all real work. Rule: unchanged ACTION+STALL
verdict+cells and file <55m old ⇒ probe+gate+wakeup, no rewrite.
Refresh triggers only: branch/verdict/cell change, integrity fix,
age ≥55m. Re-probing stays mandatory — this never licenses skipping
the entry probe, the stall verdict, or gate 21/21.

---

## COMPLETION CONTRACT
1. Live branch advanced (dead runner relaunched / ALIVE+stall passed /
   narrow integrity fix / successor only after predecessor PASS, C27
   only via its 5 gates).
2. Own wakeup armed at capped `wake_after` (≤55m; inherit/quote none).
3. `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` ends at
   **21/21 checks passed** (Phase O `2026-11-13T23:38:47Z`) AND this
   file refreshed in place (fresh UTC, ≤22KB) for controller checkpoint
   — except #40 unchanged-branch-2 sessions <55m: probe+gate+wakeup
   suffice, no rewrite (refresh on any trigger listed in Branch 2).

**END OF HANDOFF — 2026-12-13T22:54:40Z**
