# DURABLE HANDOFF - CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-16T04:13:00Z
**Repo-name priority:** decision-grade evidence that the crash-rebound edge
(21h RSI<20 buys at next open, +9%/50h exits, rebound shorts after +9%
hedged with ETH - `research_state/strategy_spec.md`) is real, or provably
underpowered. Binding requirement: Hyperliquid-native 1,013.2-day window
(`research_state/operator_archive_request_20261114T221003Z.json`, C5-T2 v2).
Public API retention blocks it; power floor unreachable on achievable data.
C25 runner ALIVE this session (probe 04:10:53Z, `NONE_RUNNER_ALIVE`); C25 is
the last cost_stress arm; C26-C32 cascade queued behind C25 PASS. Live cell
counts/ETA: LIVE STATE only - never trust numbers elsewhere in this file.

**Single source of truth:** this `HANDOFF.md` only - sole `HANDOFF*.md`;
`README.md` points here. Never create another handoff or pointerize this file.
Refresh REPLACING LIVE STATE - never append logs. File <22KB, lines <140 chars,
ASCII only (len(text)==bytes, no verifier byte-count drift). Snapshot =
probe minute only (LIVE STATE). Never copy LIVE STATE numbers elsewhere.

**Bottlenecks REMOVED this session (2026-12-16T04:13:00Z):**
- B23 Handoff size/staleness trap: prior file 21905B (<95B margin to the
  22KB self-rule) and intro/BINDING duplicated LIVE numbers (7 cells, 49/56,
  ~9.8h) already stale at probe (6 cells, 50/56, 8.4h) - sessions could obey
  the stale copy over the probe. FIXED: B-history condensed below, all
  sliding numbers confined to LIVE STATE, file well under limit again.
- B24 Successor-list decay: step 2B hand-enumerated verifiers only to C26,
  silently omitting C27 (and C28-C32 need `--direction`, so a naive
  `verify_c*` glob false-FAILs them every session). FIXED: step 2B runs the
  no-arg verifiers C13-C27 plus the directional C28-C32 with their prereg
  choices (tested live 04:14Z); the step-3 probe cascade remains
  authoritative for launching each direction.
- B25 C28 false-FAIL anchor bug FIXED (`verify_c28_focus_campaign.py`):
  C25's cost_taker_funding verdict exists before any C28 cell, so the
  anchor compared real ref totals vs zero sums and FAILed (exit 1) instead
  of PENDING. Now mismatch is judged only when every fidelity-arm cell
  exists (`fidelity_incomplete` guard); C28-a re-test = PENDING exit 0.
  No floor/tolerance changed (anchor_rule +/-1.0 intact).
- B22 Runner ALIVE, correctly left alone (probe 04:10:53Z:
  NONE_RUNNER_ALIVE, 4 workers busy, NOT_STALLED_WORKERS_BUSY, anchor OK).
  No relaunch/duplication invented; archive oracle re-run ABSENT (04:11Z) +
  readiness re-run READY (`archive_readiness_20261216T041236Z.json`,
  full-window pipeline OK, archive still absent). Next session:
  probe -> 2A -> 2B -> branch only (steps 0-4); fresh plan = FAILED (B2).
- B21 Dead runner must end relaunched: a `RESUME_C25` probe MUST end with
  the runner launched+verified ALIVE same session - ending on a dead runner
  = FAILED. Fresh-CI sessions find it dead (360m ceiling << ETA): resume
  from draw chunks is normal, never a restart. `.venv` bootstrap first.
- B19/B1 Dead env path FIXED: `.venv/bin/python` in all live emitted
  commands (`scripts/bootstrap_env.sh`); sole `/tmp/crs-venv` hit = bootstrap
  comment. Historical artifacts keep provenance strings (superseded).
- B11/B13 Sliding retention numbers + probe churn: counts live ONLY in
  LIVE STATE (re-probed every session; API window slides hourly). Readiness
  writes a new timestamped artifact each run - never hand-edit. Untracked
  `c25_draw_ckpts/*chunk*.json` are runner-owned: never delete/stage mid-cell.
- B12 Dead duplicate scripts removed (`monitor_run_19.py`,
  `finalize_run_19.py`, `_tmp_profile_okx.py`, zero references). Do not
  recreate `_19`/`_tmp` variants; base scripts are retained.
- B14 ETA-warning trap: only a probe STALL verdict of `INVESTIGATE_*`
  triggers `status_c25.sh`+ps; ETA elapsed/age alone NEVER does.
- B15 Stale branches: `origin/fix/campaign-*-20261030` lag `main` by
  thousands of commits - non-authoritative, never revive; `main` + this
  file are the sole line.
- B6/B7/B8/B17 Token fragility + concurrent writers: verifiers parse this
  file; a rewrite dropping tokens fails them spuriously. FIXED by the
  PRESERVE-VERBATIM registry below + Step-0 md5 + pre-write re-read +
  forward-only merge + serialized probes. Never parallel-probe vs runner.
- B2/B3 Contradictory orders / unverifiable acquisition: single priority
  order 0-4 below. Machine-checkable archive-oracle verdict (FOUND/ABSENT,
  step 2A) must be quoted in refreshed LIVE STATE, else session = FAILED.
- B4/B5/B18 Stale/partial pipelines flagged: old 283d readiness (wrong
  cache dir) FIXED to C5-T2 v2 full window. `hyperliquid_ironflow_wide_*`
  (283d, pseudo-symbols) and `hyperliquid_btc_eth_1h_*_verified.parquet`
  (2-symbol/283d) are NOT full-window evidence despite ready/verified names.
  Never relabel either, or OKX cross-venue data.
- B9/B10 Step-4/command decay: CPU-heavy commands named explicitly, all
  `nice -n 19 env` prefixed (historical repro strings with /tmp path are
  provenance only - never execute for new work). Token presence is not a
  verdict: verifiers re-run live every session (step 2B).
- B16/B20 Duplicate handoffs DELETED (this file sole). Runner-dead-between-
  sessions superseded by B21: re-probe every session, never trust snapshots.

---

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION
**Timestamp:** 2026-12-16T04:13:00Z
**Do not explore, re-plan, or invent campaigns.** Follow steps 0-4 IN ORDER.
Evidence chain is complete (`scripts/session_gate.py` -> 21/21 checks passed,
Phase O `2026-11-13T23:38:47Z`; `scripts/verify_campaign_evidence.py` ->
4/4 PASS; `scripts/probe_hyperliquid_blocker.py` -> BLOCKED on API
retention - bars/missing counts live in LIVE STATE only, re-probe).
Power sensitivity:
`POWER_FLOOR_UNREACHABLE_ON_ACHIEVABLE_DATA` (best P(N>=target)=0.4151).
Only path to decision-grade Hyperliquid evidence: operator archive per
C5-T2 v2, then the pipeline in step 4. No session may relabel OKX
cross-venue data, the partial Hyperliquid run, or ironflow 283d caches
as Hyperliquid full-window evidence.

### STEP 0 - Env (once)
```bash
test -x .venv/bin/python || bash scripts/bootstrap_env.sh
nice -n 19 env PYTHONPATH=. .venv/bin/python -c \
  "import pytest,numpy,pandas,requests,pyarrow; print('env_ok')"
md5sum HANDOFF.md  # record at entry; compare immediately before any write (B8)
```
Never `/tmp/crs-venv` (B1). Runner was ALIVE at handoff (04:10Z probe) -
but a fresh-CI session starts with no `.venv`/process: trust ONLY the
step-1 probe. If `RESUME_C25`, launch in THIS session (step 3) and verify
ALIVE before ending; ending on a dead runner = FAILED (B21). Never
kill/relaunch/duplicate an ALIVE runner. All session python is `nice -n 19`.

### STEP 1 - Entry probe (always, first)
```bash
nice -n 19 bash scripts/next_c25_action.sh
```
Branch EXACTLY on its single `ACTION:` line (step 3). Re-probe every
session; never trust LIVE STATE counts over a fresh probe.

### STEP 2A - Archive oracle (HEAVY WORK, mandatory every session)
Run verbatim; quote its verdict line in refreshed LIVE STATE:
```bash
for d in research_state/archives/hyperliquid_1h_full_20231220_20260928 \
         research_state/cache/hyperliquid_1h_full_20231220_20260928; do
  test -d "$d" && echo "ARCHIVE_FOUND $d" || echo "ARCHIVE_ABSENT $d"
done
ls research_state/archives/ | grep -i hyperliquid || true
```
- `ARCHIVE_ABSENT`: record blocker, campaign = NOT_RUN. Do not fabricate.
- `ARCHIVE_FOUND`: verify C5-T2 predicates before any ingest - Hyperliquid-
  native `SOURCES.md`, window 2023-12-20T17:19:21Z..2026-09-28T23:00:00Z
  (24,319 bars/sym), >=24 symbols, >=10 crash days, non-synthetic, per-file
  SHA256, trailing-24h volume >=$5M. Any predicate false => NOT_EVIDENCE, stop.

### STEP 2B - Successor readiness (every session; launch only per step 3)
Heavy work = 2A + this ONE successor-readiness pass + step-3 branch +
wakeup. NOT free-exit audits. The `run_c25_durable.sh` line below is ONLY
for probe `RESUME_C25` (launch via `background_process start`, step 3 -
never foreground); skip it on the `NONE_RUNNER_ALIVE` branch:
```bash
# RESUME_C25 branch only, via background_process persistent=true:
#   bash scripts/run_c25_durable.sh  # bootstraps .venv, refuses duplicates
nice -n 19 bash scripts/status_c25.sh
nice -n 19 bash scripts/check_c25_anchor.sh
nice -n 19 bash scripts/eta_c25.sh
for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done
nice -n 19 .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py
for n in 13 14 15 19 20 21 22 23 24 25 26 27; do
  f="scripts/verify_c${n}_focus_campaign.py"; echo "== $f"
  nice -n 19 env PYTHONPATH=. .venv/bin/python "$f" || echo "VERIFY_FAIL $f"; done
# Directional verifiers (require --direction; bare glob = argparse FAIL):
for d in "verify_c28_focus_campaign.py --direction c28-a" \
         "verify_c29_focus_campaign.py --direction c29-a" \
         "verify_c30_focus_campaign.py --direction c30-a" \
         "verify_c31_focus_campaign.py --direction c31-a" \
         "verify_c32_focus_campaign.py --direction c32-a"; do
  echo "== $d"; nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/$d \
    || echo "VERIFY_FAIL $d"; done
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/check_archive_readiness.py
```
Verifier expectations: C6/C13/C14/C19/C20/C21/C22/C23/C24 PASS; C15
`BLOCKED_EVIDENCED_DATA_REQUIRED` (exit 0, expected); C25/C26/C27 and
directional C28-a/C29-a/C30-a/C31-a/C32-a PENDING-correct while incomplete
(C28 anchor guard = B25). C28-b/c run only once their prereg exists (probe
cascade, step 3). Any other verdict = fix only that condition (step 3). `VERIFY_FAIL` or
`BASHN FAIL` on any line = FAILED session until fixed. Then: arm wakeup
at probe `wake_after` (<=55m); refresh LIVE STATE only on branch/verdict/
cell change or age >=55m (B2 anti-churn); end cleanly. No busy-wait sleeps.
No C26+ launch, no campaign CPU.

### STEP 3 - Probe-driven branches (exactly one ACTION per probe)
- `RESUME_C25`: launch once, THIS session -
  `background_process start command="bash scripts/run_c25_durable.sh" persistent=true`
  then `bash scripts/status_c25.sh` + `next_c25_action.sh` MUST show
  RUNNER ALIVE / workers busy before ending (B21; else FAILED). Then arm
  wakeup, refresh LIVE STATE, end. No other campaign CPU.
- `FIX_C*_INTEGRITY` / `P0_STOP_ANCHOR_MISMATCH`: run probe's verifier, fix
  ONLY the failing condition, resume once. Never relax floors/prereg.
- `LAUNCH_C26`...`LAUNCH_C32` (+`NONE_C*_RUNNER_ALIVE`): predecessor PASS
  only, same-session, probe's exact launch/status commands.
  `ACQUIRE_C27_BINGX_DATA_FIRST`: read
  `research_state/c27_retention_decision_20261212T203544Z.*` gates 1-4 first.
- `CASCADE_COMPLETE_REVERIFY`: re-run session_gate + verifiers, refresh,
  relaunch nothing.

### STEP 4 - Archive pipeline (only if 2A = FOUND + predicates pass)
Ingest/provenance/universe checks may run now; CPU-heavy `run_real_campaign`
+ pytest only when probe ACTION is not NONE_RUNNER_ALIVE (else record
`FOUND_READY_TO_RUN`, arm wakeup - B2/B9). Fail-closed, in order:
```bash
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/fetch_hyperliquid_candles.py \
  --source archive --input-archive <ARCHIVE_PATH> --symbols <SYMBOL_LIST> \
  --start 2023-12-20T17:19:21Z --end 2026-09-28T23:00:00Z \
  --cache-dir research_state/cache/hyperliquid_1h_full_20231220_20260928
nice -n 19 env PYTHONPATH=. .venv/bin/python -c "
import json,sys
m=json.load(open('research_state/cache/hyperliquid_1h_full_20231220_20260928/provenance.json'))
ok=m.get('summary',{}).get('all_complete') is True and \
   m.get('summary',{}).get('ready_for_real_campaign') is True and \
   m.get('fabricated_data') is not True
print(m.get('summary',{}).get('all_complete'), m.get('summary',{}).get('ready_for_real_campaign'), m.get('fabricated_data'))
sys.exit(0 if ok else 1)"
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/derive_verified_universe.py \
  --manifest research_state/cache/hyperliquid_1h_full_20231220_20260928/provenance.json \
  --cache-dir research_state/cache/hyperliquid_1h_full_20231220_20260928 \
  --output research_state/universe_hyperliquid_full_verified.json
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/run_real_campaign.py \
  --manifest research_state/cache/hyperliquid_1h_full_20231220_20260928/provenance.json \
  --cache-dir research_state/cache/hyperliquid_1h_full_20231220_20260928 \
  --universe-file research_state/universe_hyperliquid_full_verified.json \
  --output-prefix campaign_results_real_hyperliquid_full --apply-vault-fees
nice -n 19 env PYTHONPATH=. .venv/bin/python -m pytest -q -rs && sha256sum \
  research_state/campaign_results_real_hyperliquid_full*.json \
  research_state/universe_hyperliquid_full_verified.json
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py && \
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py
```

### HANDOFF WRITE GUARD - B6/B7/B8, mandatory on any refresh
Re-read file + `md5sum HANDOFF.md` immediately before writing; if hash changed
since entry, merge forward-only from live file - NEVER overwrite with a stale
copy. Refresh REPLACES LIVE STATE only; keep file <22KB, lines <140 chars.
PRESERVE VERBATIM (verifier-parsed reference tokens - NOT acceptance claims;
run each verifier for its verdict):
C6-T1 campaign_results_real_okx_multiyear verify_next_focus_campaign.py |
C13 verify_c13_focus_campaign.py | C14 verify_c14_focus_campaign.py 20261116T001200Z |
C19-T1 verify_c19_focus_campaign.py | C20-T1 verify_c20_focus_campaign.py |
C21-T1 verify_c21_focus_campaign.py | INITIAL TASK MESSAGE session_gate.py |
21/21 checks passed probe_hyperliquid_blocker.py verify_campaign_evidence.py

### FORBIDDEN ESCAPES - ANY = FAILED SESSION
- Plan-only/exploration-only session; skipping step 1 probe or 2A oracle
- Ending a `RESUME_C25` session without verified-ALIVE runner (B21);
  ending ALIVE-branch session without 2A verdict quoted in LIVE STATE
- Killing/relaunching/duplicating ALIVE runner; stealing CPU (no nice -n 19);
  deleting/staging runner-owned draw chunks mid-cell (B13)
- Relabeling OKX/partial/ironflow-283d as Hyperliquid evidence; fabricating data
- Lowering floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata)
- Repeated glob-audit churn with no oracle verdict, cell change, or fix (B2)
- Overwriting HANDOFF from a stale copy, or dropping PRESERVE tokens (B6-B8)
- Parallel/duplicated probes or verifiers, or rewriting HANDOFF while a
  sibling session holds a fresher hash - serialize, merge forward-only (B17)
- Copying LIVE STATE numbers outside LIVE STATE, or letting this file
  approach 22KB again without condensing B-history first (B23)

### BINDING EVIDENCE
- `session_gate.py` -> 21/21 checks passed (Phase O `2026-11-13T23:38:47Z`)
- `verify_campaign_evidence.py` -> 4/4 evidence verified (`mode: blocked`)
- `probe_hyperliquid_blocker.py` -> BLOCKED on API retention (LIVE STATE only)
- C5-T2 v2 request OPEN: `research_state/operator_archive_request_20261114T221003Z.json`
- Power: `POWER_FLOOR_UNREACHABLE_ON_ACHIEVABLE_DATA` (best P(N>=target)=0.4151)

**The heavy work IS steps 1+2A every session, the probe cascade in step 3,
and the step-4 pipeline on archive arrival. A plan instead = FAILED.**

---

## LIVE STATE - single snapshot, re-derived 2026-12-16T04:10:53Z
- **Probe ACTION: NONE_RUNNER_ALIVE** (2026-12-16T04:10:53Z); left alone,
  no relaunch/duplication (B22). C25+C26 PENDING-correct
- **RUNNER: ALIVE** - B21 persistent relaunch running (main + 4 workers busy
  at 04:11Z; PIDs are probe-minute only, re-probe). `.venv` present
- **ANCHOR: OK** - cost_base reproduces C24 d15 exactly (16/16 cells, 04:11Z)
- **C25 progress: 6 real cells remaining** (50/56 complete); next cells:
  cost_stress/mexc/2025, cost_stress/mexc/2026YTD, cost_stress/bitget/2023,
  cost_stress/bitget/2024, cost_stress/bitget/2025, cost_stress/bitget/2026YTD;
  8 UNAVAILABLE_FUNDING skipped (okx cost_taker_funding + cost_stress arms)
- **In-flight: cost_stress_mexc_2025**; 3 perm chunks / 0 placebo on disk
  (chunk00002 untracked at probe - runner-owned, B13); workers_busy=4
- **STALL verdict: NOT_STALLED_WORKERS_BUSY** (04:10:53Z)
- **ETA at 04:11Z: ~8.4h median (-> ~2026-12-16T12:32Z, +/-30%)**
  (360-min job ceiling << ETA: resume-across-sessions is normal, B21)
- **Pacing: wake_after=45m** (<=6 cells left; CI `*/5` cron in
  `.github/workflows/main.yml` + own wakeup are the durable schedulers)
- **Archive oracle 2026-12-16T04:11Z: ARCHIVE_ABSENT** - no
  `hyperliquid_1h_full_20231220_20260928` in archives/ or cache/ (B3 check run)
- **check_archive_readiness.py: READY** - artifact
  `archive_readiness_20261216T041236Z.json`; full-window C5-T2 v2 pipeline
  scripts/flags OK, archive still ABSENT; re-run next session (B13)
- **Successors (re-run this session 04:11-04:15Z):** C6/C13/C14/C19/C20/C21/
  C22/C23/C24 PASS; C15 BLOCKED_EVIDENCED_DATA_REQUIRED (expected, exit 0);
  C25/C26/C27 PENDING-correct; directional C29-a/C30-a/C31-a/C32-a PENDING;
  C28-a PENDING after B25 fix (was false FAIL exit 1); PYCOMPILE_OK_ALL +
  bash-n clean (glob); `/tmp/crs-venv` grep = bootstrap comment only.
- **session_gate.py: 21/21 checks PASS** (Phase O `2026-11-13T23:38:47Z`)
- **verify_campaign_evidence.py: 4/4 PASS**, hyperliquid_blocker `mode: blocked`
- **Blocker probe this session (sliding, B11):** 3127 max bars served /
  3665 missing / earliest served 2026-05-21T17:00:00Z; `FULL_283D_BLOCKED_`
  `BY_API_RETENTION` (rewrote `hyperliquid_retention_probe.json` - expected)
- **C5-T2 operator archive: OPEN/ABSENT** - 1,013.2d, 24,319 bars/sym, >=24 syms
- **C6 (C6-T1): COMPLETE** - `campaign_results_real_okx_multiyear` PASS
- **C26-C32: BLOCKED on C25** - strict order via probe cascade (step 3)
- **Hyperliquid partial/ironflow-283d/btc-eth-2sym: NOT_EVIDENCE** (B5/B18)

---

## NEXT FOCUS CAMPAIGN - heavy work, non-optional
**Priority: (1) C25->C32 probe cascade to completion; (2) C5-T2 archive.**
Crash-rebound is underpowered on all available data (283d spec window =
0.33% power; best P(N>=10)=0.4151). No parameter search or cross-venue
substitution produces decision-grade Hyperliquid evidence. Execution table:

| # | Action | Verification (MUST PASS) |
|---|--------|--------------------------|
| 1 | Probe + branch (steps 1,3) | exactly one ACTION executed; ALIVE runner untouched |
| 2 | Archive oracle (step 2A) | ARCHIVE_FOUND/ABSENT quoted in LIVE STATE |
| 3 | Successor readiness (step 2B) | PYCOMPILE_OK_ALL; bash-n clean; no VERIFY_FAIL; gate 21/21 |
| 4 | Cascade C25->C32 (step 3) | each predecessor PASS before launch; consolidated verdicts |
| 5 | Archive ingest->campaign (step 4) | provenance all_complete+ready, fabricated!=True; REAL run; gates PASS |

**If archive ABSENT at step 5: NOT_RUN. Record blocker (2A + blocker probe). STOP.**

---

## BOTTLENECKS (remaining, condensed - replace, never append)
1. **Operator archive absent** - only unblock for Hyperliquid evidence (2A).
2. **API retention** - early Hyperliquid bars missing (counts: LIVE STATE only).
3. **Power floor** - unreachable on achievable data; 1,013.2d window binds.
4. **C25 CPU saturation** - 4 workers on the runner; `nice -n 19`, never add CPU.
5. **Single-writer handoff + serialized probes** - Step-0 md5 + pre-write
   re-read + forward-only merge (B8/B17); never parallel probes vs runner.
6. **Stale `origin/fix/*20261030` branches** - non-authoritative; ignore (B15).
7. **Handoff size discipline** - condense B-history before appending (B23).

## COMPLETION CONTRACT
COMPLETE iff ALL: (1) probe run + ACTION branch executed exactly (RESUME_C25
=> runner launched AND verified ALIVE same session, B21); (2) 2A oracle
verdict quoted in LIVE STATE; (3) step-2B successor pass done once
(no-arg C13-C27 + directional C28-a-C32-a, no VERIFY_FAIL/BASHN FAIL); (4) session_gate -> 21/21 checks passed +
verify_campaign_evidence -> 4/4; (5) this file refreshed in-place, fresh UTC,
<22KB, no LIVE numbers outside LIVE STATE.

**END OF HANDOFF - 2026-12-16T04:13:00Z**
