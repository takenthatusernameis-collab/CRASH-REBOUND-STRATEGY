# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-16T03:13:59Z
**Repo-name priority:** decision-grade evidence that the crash-rebound edge
(21h RSI<20 buys at next open, +9%/50h exits, rebound shorts after +9%
hedged with ETH — `research_state/strategy_spec.md`) is real, or provably
underpowered. Binding requirement: Hyperliquid-native 1,013.2-day window
(`research_state/operator_archive_request_20261114T221003Z.json`, C5-T2 v2).
Public API retention blocks it; power floor unreachable on achievable data.
C25 runner RELAUNCHED this session (persistent, ALIVE at 03:13Z, anchor OK);
7 real cells remaining (49/56). C26→C32 cascade queued behind C25 PASS.

**Single source of truth:** this `HANDOFF.md` only — sole `HANDOFF*.md`;
`README.md` points here. Never create another handoff or pointerize this file.
Refresh REPLACING LIVE STATE — never append logs. File <22KB, lines <140 chars.
Snapshot = probe minute only (see LIVE STATE). Never copy LIVE STATE numbers
elsewhere in this file.

**Bottlenecks REMOVED this session (2026-12-16T03:13:59Z; prior 2026-12-15):**
- B21 Dead runner relaunched (entry probe 03:12:50Z: RUNNER NOT ALIVE,
  `.venv` missing on fresh CI, ACTION RESUME_C25, anchor OK). FIXED same
  session, not deferred: bootstrapped `.venv` (`env_ok`), re-ran full
  successor set (C6/C13/C14/C19/C20/C21/C22/C23/C24 PASS, C15 BLOCKED_evidenced,
  C25/C26 PENDING-correct, gate 21/21, evidence 4/4, PYCOMPILE_OK_ALL,
  bash-n clean, sole `/tmp/crs-venv` hit = bootstrap comment), then launched
  `background_process start "bash scripts/run_c25_durable.sh" persistent=true`
  (bgp_27cd7147d001mu4FXuiNuyKz2e). Verified 03:13:40Z: RUNNER ALIVE,
  4 workers busy, `NOT_STALLED_WORKERS_BUSY`, ACTION NONE_RUNNER_ALIVE.
  LESSON (binding below): a RESUME_C25 probe MUST end with the runner
  launched+verified ALIVE in the same session — ending on a dead runner =
  FAILED. Fresh-CI sessions will find it dead again (360m job ceiling <<
  9.8h ETA): resume from draw chunks is the normal path, never a restart.
- B19 Incomplete B1 fix (fixed prior session 12:43Z): 11 builder/runner
  scripts emitted `/tmp/crs-venv/bin/python`; `finish_c20_detached.sh`
  bootstrapped it. FIXED: `.venv/bin/python` in all live emitted commands;
  sole remaining hit = bootstrap comment. Historical artifacts keep
  provenance strings (superseded). Re-grep verified clean this session.
- B11 Sliding retention numbers duplicated in intro/BINDING/BOTTLENECKS decay
  daily (API window slid: blocker bars fell by 10:36Z re-probe). FIXED:
  duplicated counts removed — LIVE STATE is their sole copy, re-probed every
  session. Step-2B block now also runs C13–C25 verifiers (B10 decay fix:
  prose-only re-runs do not survive a rewrite; the command block does).
- B12 Dead duplicate scripts removed (forward-only merge over concurrent
  10:39:14Z writer, B8): `scripts/monitor_run_19.py`, `finalize_run_19.py`,
  `_tmp_profile_okx.py` deleted — zero references in py/sh/yml/md/tests,
  near-dups of base `monitor_run.py`/`finalize_run.py` (retained) pointing at
  nonexistent `research_state/handoff.md`. Glob audits unambiguous again;
  PYCOMPILE_OK_ALL + bash-n clean post-removal. Do not recreate `_19`/`_tmp`.
- B13 Probe-artifact churn is expected, not corruption: blocker probe
  rewrites `hyperliquid_retention_probe.json`; readiness writes a new
  timestamped artifact each run — never hand-edit. Untracked
  `c25_draw_ckpts/*chunk*.json` are runner-owned: never delete/stage mid-cell.
- B14 ETA-warning trap: `eta_c25.sh` WARNING tempted kills. FIXED in step 2B:
  only a probe STALL verdict of `INVESTIGATE_*` triggers `status_c25.sh`+ps;
  ETA elapsed/age alone NEVER does. Permutation variance is expected.
- B15 Stale branches flagged: `origin/fix/campaign-*-20261030` sit thousands
  of checkpoint commits behind `main` — non-authoritative, never revive or
  cherry-pick; `main` + this file are the sole line. Likewise the sole
  `/tmp/crs-venv` grep hit in live paths is a bootstrap comment (B1), not a
  live path — do not re-fix it.
- B6 C6-verify regression: 08:52Z rewrite dropped tokens `C6-T1` /
  `campaign_results_real_okx_multiyear`, so `verify_next_focus_campaign.py`
  FAILed `handoff_references_c6` despite C6 artifacts PASS. FIXED forward-only
  from live file (tokens restored in LIVE STATE); re-verify PASS post-write.
- B7 Token-registry fragility (B6 class): verifiers C13/C14/C19/C20/C21 also
  parse HANDOFF.md; a rewrite dropping their tokens fails them spuriously.
  FIXED: PRESERVE-VERBATIM registry in INITIAL TASK (references, not claims).
- B8 Concurrent writers: two sessions rewrote this file same-VM 09:34–09:37Z;
  B6 survived only by forward-only luck. FIXED: Step-0 md5 + pre-write
  re-read + forward-only merge is now mandatory (see write guard below).
- B9 Step-4 ambiguity: "step 5 CPU" named no such step; commands lacked nice.
  FIXED: CPU-heavy commands named explicitly, all `nice -n 19 env` prefixed.
  Scope note (B1): live cascade/readiness paths re-grep clean 09:38Z;
  historical research_state repro strings keep /tmp path as provenance —
  superseded by .venv commands here; never execute them for new work.
- B1 Dead env path: all commands used `/tmp/crs-venv` (wiped between sessions;
  `scripts/bootstrap_env.sh:6-10` defaults `.venv`). Every literal Step-1 run
  failed on fresh CI. FIXED: `.venv` + bootstrap everywhere below; emitted
  commands in `scripts/check_archive_readiness.py` fixed likewise. The C5-T2
  JSON's env path is superseded by this file (window/predicates unchanged).
- B2 Contradictory orders: "archive-or-STOP" vs probe branch "cheap checks
  only, END" let sessions satisfy one by violating the other, or loop on
  glob-audits. FIXED: single priority order 0–4 below. Archive-oracle check
  (step 2A) is mandatory HEAVY work during ALIVE — no CPU theft, no free exit.
- B3 Unverifiable "attempt acquisition": prose claims passed as work. FIXED:
  machine-checkable archive-oracle verdict (FOUND/ABSENT, step 2A) must be
  quoted in refreshed LIVE STATE, else session = FAILED.
- B4 Stale 283-day readiness pipeline (2025 window, wrong cache dir) emitted
  by `check_archive_readiness.py`. FIXED to C5-T2 v2 full window (see B1).
- B5 Trap flagged: `hyperliquid_ironflow_wide_20261115T234000Z` provenance
  (283d/6792 bars) lists pseudo-symbols `COMPLETE:`/`COUNT:`/`INCOMPLETE`;
  its `ready=True` is NOT full-window evidence. Never relabel it.
- B18 Second partial trap (extends B5): `hyperliquid_btc_eth_1h_20251220_`
  `20260928_verified.parquet` in archives/ is 2-symbol/283d only — NOT
  full-window evidence despite "verified" in the name. Never relabel it.
- B10 Token presence ≠ verdict: PRESERVE tokens can survive while artifacts
  regress. FIXED forward-only: re-run C13–C24 verifiers live each session
  (this session: all PASS, C15 BLOCKED_evidenced, C25/C26 PENDING-correct).
  `archive_readiness_*.json` stays tracked provenance. Verdicts only from
  live runs — LIVE STATE numbers are probe-minute only, always re-probe.
- B16 Duplicate/conflicting `HANDOFF_*.md` contradicted the single-runner
  plan. DELETED — `HANDOFF.md` is the sole durable handoff. None may exist.
- B20 Runner dead between sessions (03:10Z: no process, `.venv` wiped).
  Superseded by B21: this session relaunched+verified ALIVE. Re-probe
  every session; never trust stale LIVE STATE counts. See B21 lesson.

---

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION
**Timestamp:** 2026-12-16T03:13:59Z
**Do not explore, re-plan, or invent campaigns.** Follow steps 0–4 IN ORDER.
Evidence chain is complete (`scripts/session_gate.py` → 21/21 checks passed,
Phase O `2026-11-13T23:38:47Z`; `scripts/verify_campaign_evidence.py` →
4/4 PASS; `scripts/probe_hyperliquid_blocker.py` → BLOCKED on API
retention — bars/missing counts live in LIVE STATE only, re-probe).
Power sensitivity:
`POWER_FLOOR_UNREACHABLE_ON_ACHIEVABLE_DATA` (best P(N≥target)=0.4151).
Only path to decision-grade Hyperliquid evidence: operator archive per
C5-T2 v2, then the pipeline in step 4. No session may relabel OKX
cross-venue data, the partial Hyperliquid run, or ironflow 283d caches
as Hyperliquid full-window evidence.

### STEP 0 — Env (once)
```bash
test -x .venv/bin/python || bash scripts/bootstrap_env.sh
nice -n 19 env PYTHONPATH=. .venv/bin/python -c \
  "import pytest,numpy,pandas,requests,pyarrow; print('env_ok')"
md5sum HANDOFF.md  # record at entry; compare immediately before any write (B8)
```
Never `/tmp/crs-venv` (B1). Runner was ALIVE at handoff (03:13Z, relaunched
B21) — but a fresh-CI session starts with no `.venv`/process: trust ONLY
the step-1 probe. If `RESUME_C25`, launch in THIS session (step 3) and
verify ALIVE before ending; ending on a dead runner = FAILED (B21). Never
kill/relaunch/duplicate an ALIVE runner. All session python is `nice -n 19`.

### STEP 1 — Entry probe (always, first)
```bash
nice -n 19 bash scripts/next_c25_action.sh
```
Branch EXACTLY on its single `ACTION:` line (step 3). Re-probe every
session; never trust LIVE STATE counts over a fresh probe.

### STEP 2A — Archive oracle (HEAVY WORK, mandatory every session)
Run verbatim; quote its verdict line in refreshed LIVE STATE:
```bash
for d in research_state/archives/hyperliquid_1h_full_20231220_20260928 \
         research_state/cache/hyperliquid_1h_full_20231220_20260928; do
  test -d "$d" && echo "ARCHIVE_FOUND $d" || echo "ARCHIVE_ABSENT $d"
done
ls research_state/archives/ | grep -i hyperliquid || true
```
- `ARCHIVE_ABSENT`: record blocker, campaign = NOT_RUN. Do not fabricate.
- `ARCHIVE_FOUND`: verify C5-T2 predicates before any ingest — Hyperliquid-
  native `SOURCES.md`, window 2023-12-20T17:19:21Z..2026-09-28T23:00:00Z
  (24,319 bars/sym), ≥24 symbols, ≥10 crash days, non-synthetic, per-file
  SHA256, trailing-24h volume ≥$5M. Any predicate false ⇒ NOT_EVIDENCE, stop.

### STEP 2B — Successor readiness (every session; launch only per step 3)
Heavy work = 2A + this ONE successor-readiness pass + step-3 branch +
wakeup. NOT free-exit audits. The `run_c25_durable.sh` line below is ONLY
for probe `RESUME_C25` (launch via `background_process start`, step 3 —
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
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_c13_focus_campaign.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_c14_focus_campaign.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_c15_focus_campaign.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_c19_focus_campaign.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_c20_focus_campaign.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_c21_focus_campaign.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_c22_focus_campaign.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_c23_focus_campaign.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_c24_focus_campaign.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py
```
Verifier expectations: C6/C13/C14/C19/C20/C21/C22/C23/C24 PASS; C15
`BLOCKED_EVIDENCED_DATA_REQUIRED` (exit 0, expected); C25/C26 PENDING-correct
while incomplete. Any other verdict = fix only that condition (step 3).
Then: arm wakeup ≤55m (probe `wake_after`); refresh
LIVE STATE only on branch/verdict/cell change or age ≥55m (B2 anti-churn);
end cleanly. No busy-wait sleeps. No C26+ launch, no campaign CPU.

### STEP 3 — Probe-driven branches (exactly one ACTION per probe)
- `RESUME_C25`: launch once, THIS session —
  `background_process start command="bash scripts/run_c25_durable.sh" persistent=true`
  then `bash scripts/status_c25.sh` + `next_c25_action.sh` MUST show
  RUNNER ALIVE / workers busy before ending (B21; else FAILED). Then arm
  wakeup, refresh LIVE STATE, end. No other campaign CPU.
- `FIX_C*_INTEGRITY` / `P0_STOP_ANCHOR_MISMATCH`: run probe's verifier, fix
  ONLY the failing condition, resume once. Never relax floors/prereg.
- `LAUNCH_C26`…`LAUNCH_C32` (+`NONE_C*_RUNNER_ALIVE`): predecessor PASS only,
  same-session, probe's exact launch/status commands. `ACQUIRE_C27_BINGX_DATA_FIRST`:
  read `research_state/c27_retention_decision_20261212T203544Z.*` gates 1–4 first.
- `CASCADE_COMPLETE_REVERIFY`: re-run session_gate + verifiers, refresh, relaunch nothing.

### STEP 4 — Archive pipeline (only if 2A = FOUND + predicates pass)
Ingest/provenance/universe checks may run now; CPU-heavy `run_real_campaign`
+ pytest only when probe ACTION ≠ NONE_RUNNER_ALIVE (else record
`FOUND_READY_TO_RUN`, arm wakeup — B2/B9). Fail-closed, in order:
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

### HANDOFF WRITE GUARD — B6/B7/B8, mandatory on any refresh
Re-read file + `md5sum HANDOFF.md` immediately before writing; if hash changed
since entry, merge forward-only from live file — NEVER overwrite with a stale
copy. Refresh REPLACES LIVE STATE only; keep file <22KB, lines <140 chars.
PRESERVE VERBATIM (verifier-parsed reference tokens — NOT acceptance claims;
run each verifier for its verdict):
C6-T1 campaign_results_real_okx_multiyear verify_next_focus_campaign.py |
C13 verify_c13_focus_campaign.py | C14 verify_c14_focus_campaign.py 20261116T001200Z |
C19-T1 verify_c19_focus_campaign.py | C20-T1 verify_c20_focus_campaign.py |
C21-T1 verify_c21_focus_campaign.py | INITIAL TASK MESSAGE session_gate.py |
21/21 checks passed probe_hyperliquid_blocker.py verify_campaign_evidence.py

### FORBIDDEN ESCAPES — ANY = FAILED SESSION
- Plan-only/exploration-only session; skipping step 1 probe or 2A oracle
- Ending a `RESUME_C25` session without verified-ALIVE runner (B21);
  ending ALIVE-branch session without 2A verdict quoted in LIVE STATE
- Killing/relaunching/duplicating ALIVE runner; stealing CPU (no nice -n 19);
  deleting/staging runner-owned draw chunks mid-cell (B13)
- Relabeling OKX/partial/ironflow-283d as Hyperliquid evidence; fabricating data
- Lowering floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata)
- Repeated glob-audit churn with no oracle verdict, cell change, or fix (B2)
- Overwriting HANDOFF from a stale copy, or dropping PRESERVE tokens (B6–B8)
- Parallel/duplicated probes or verifiers, or rewriting HANDOFF while a
  sibling session holds a fresher hash — serialize, merge forward-only (B17)

### BINDING EVIDENCE
- `session_gate.py` → 21/21 checks passed (Phase O `2026-11-13T23:38:47Z`)
- `verify_campaign_evidence.py` → 4/4 evidence verified (`mode: blocked`)
- `probe_hyperliquid_blocker.py` → BLOCKED on API retention (LIVE STATE only)
- C5-T2 v2 request OPEN: `research_state/operator_archive_request_20261114T221003Z.json`
- Power: `POWER_FLOOR_UNREACHABLE_ON_ACHIEVABLE_DATA` (best P(N≥target)=0.4151)

**The heavy work IS steps 1+2A every session, the probe cascade in step 3,
and the step-4 pipeline on archive arrival. A plan instead = FAILED.**

---

## LIVE STATE — single snapshot, re-derived 2026-12-16T03:13:40Z
- **Probe ACTION: NONE_RUNNER_ALIVE** (2026-12-16T03:13:40Z, after B21
  relaunch); entry probe 03:12:50Z was RESUME_C25. C25+C26 PENDING
- **RUNNER: ALIVE** — relaunched this session, persistent
  (bgp_27cd7147d001mu4FXuiNuyKz2e; main PID 4685 + 4 workers at 03:13Z —
  PIDs are probe-minute only, re-probe). `.venv` bootstrapped this session
- **ANCHOR: OK** — cost_base reproduces C24 d15 exactly (16/16 cells)
- **C25 progress: 7 real cells remaining** (49/56); 8 UNAVAILABLE_FUNDING skipped
- **In-flight: cost_stress_mexc_2024**; 35 perm chunks (35 perm/0 placebo);
  newest chunk is a stale future-cell leftover; workers_busy=4 at relaunch
- **STALL verdict: NOT_STALLED_WORKERS_BUSY** (03:13:40Z; entry was
  RUNNER_DEAD — resolved by B21 relaunch, not an investigation)
- **ETA at 03:12Z: ~9.8h median (→2026-12-16T12:58Z) / conservative longer**
  (360-min job ceiling << ETA: resume-across-sessions is normal, B21)
- **Pacing: wake_after=55m** (>6 cells left; CI cron is durable scheduler)
- **Archive oracle 2026-12-16T03:13Z: ARCHIVE_ABSENT** — no
  `hyperliquid_1h_full_20231220_20260928` in archives/ or cache/ (B3 check run)
- **check_archive_readiness.py: READY** — artifact
  `archive_readiness_20261216T031309Z.json`; full-window C5-T2 v2 pipeline
  scripts/flags OK, archive still ABSENT; re-run next session (B13)
- **Successors (re-run this session 03:13Z):** C6/C13/C14/C19/C20/C21/C22/
  C23/C24 PASS; C15 BLOCKED_EVIDENCED_DATA_REQUIRED (expected); C25/C26
  PENDING-correct; PYCOMPILE_OK_ALL + bash-n clean; `/tmp/crs-venv` grep =
  bootstrap comment only. Never trust this snapshot — re-run step 2B.
- **session_gate.py: 21/21 checks PASS** (Phase O `2026-11-13T23:38:47Z`)
- **verify_campaign_evidence.py: 4/4 PASS**, hyperliquid_blocker `mode: blocked`
  (3128/6792 bars, 3664 missing, earliest served 2026-05-21T16:00:00Z) — B11
- **C5-T2 operator archive: OPEN/ABSENT** — 1,013.2d, 24,319 bars/sym, ≥24 syms
- **C6 (C6-T1): COMPLETE** — `campaign_results_real_okx_multiyear` verifier PASS
  (re-run this session), keep `campaign_results_real_okx_multiyear` intact
- **C26–C32: BLOCKED on C25** — strict order via probe cascade (step 3)
- **Hyperliquid partial/ironflow-283d/btc-eth-2sym: NOT_EVIDENCE** — never
  relabel (B5/B18)

---

## NEXT FOCUS CAMPAIGN — heavy work, non-optional
**Priority: (1) C25→C32 probe cascade to completion; (2) C5-T2 archive.**
Crash-rebound is underpowered on all available data (283d spec window =
0.33% power; best P(N≥10)=0.4151). No parameter search or cross-venue
substitution produces decision-grade Hyperliquid evidence. Execution table:

| # | Action | Verification (MUST PASS) |
|---|--------|--------------------------|
| 1 | Probe + branch (steps 1,3) | exactly one ACTION executed; ALIVE runner untouched |
| 2 | Archive oracle (step 2A) | ARCHIVE_FOUND/ABSENT quoted in LIVE STATE |
| 3 | Successor readiness (step 2B) | PYCOMPILE_OK_ALL; C6 PASS; C26 PENDING; gate 21/21 |
| 4 | Cascade C25→C32 (step 3) | each predecessor PASS before launch; consolidated verdicts |
| 5 | Archive ingest→campaign (step 4) | provenance all_complete+ready, fabricated≠True; REAL run; gates PASS |

**If archive ABSENT at step 5: NOT_RUN. Record blocker (2A + blocker probe). STOP.**

---

## BOTTLENECKS (remaining, condensed — replace, never append)
1. **Operator archive absent** — only unblock for Hyperliquid evidence (2A).
2. **API retention** — early Hyperliquid bars missing (counts: LIVE STATE only).
3. **Power floor** — unreachable on achievable data; 1,013.2d window binds.
4. **C25 CPU saturation** — 4 workers ~9.8h ETA; nice -n 19, never add CPU work.
5. **Single-writer handoff + serialized probes** — Step-0 md5 + pre-write
   re-read + forward-only merge (B8/B17); never parallel probes vs runner.
6. **Stale `origin/fix/*20261030` branches** — non-authoritative; ignore (B15).

## COMPLETION CONTRACT
COMPLETE iff ALL: (1) probe run + ACTION branch executed exactly (RESUME_C25
=> runner launched AND verified ALIVE same session, B21); (2) 2A oracle
verdict quoted in LIVE STATE; (3) step-2B successor pass done once;
(4) session_gate → 21/21 checks passed + verify_campaign_evidence → 4/4;
(5) this file refreshed in-place, fresh UTC.

**END OF HANDOFF — 2026-12-16T03:13:59Z**
