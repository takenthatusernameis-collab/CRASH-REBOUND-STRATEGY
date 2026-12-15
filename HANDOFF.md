# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Timestamp:** 2026-12-15T09:42:50Z
**Repo-name priority:** decision-grade evidence that the crash-rebound edge
(21h RSI<20 buys at next open, +9%/50h exits, rebound shorts after +9%
hedged with ETH — `research_state/strategy_spec.md`) is real, or provably
underpowered. Binding requirement: Hyperliquid-native 1,013.2-day window
(`research_state/operator_archive_request_20261114T221003Z.json`, C5-T2 v2).
Public API retention blocks it; power floor unreachable on achievable data.
C25 cross-venue cost campaign runs in background; C26→C32 cascade queued.

**Single source of truth:** this `HANDOFF.md` only — sole `HANDOFF*.md`;
`README.md` points here. Never create another handoff or pointerize this file.
Refresh REPLACING LIVE STATE — never append logs. File <22KB, lines <140 chars.
Snapshot = probe minute only (see LIVE STATE). Never copy LIVE STATE numbers
elsewhere in this file.

**Bottlenecks REMOVED this session (2026-12-15T09:42:50Z):**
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
- B10 Token presence ≠ verdict (09:42:50Z): PRESERVE tokens can survive a
  rewrite while artifacts regress. FIXED forward-only: this session re-ran
  C13/C14/C19/C20/C21 (+C22/C24) verifiers — all PASS, C25/C26 PENDING-correct;
  no code/provenance change needed. `archive_readiness_*.json` stays tracked
  provenance (never gitignore; regenerate, don't hand-edit). Verdicts only
  from live runs — LIVE STATE numbers are probe-minute only, always re-probe.

---

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION
**Timestamp:** 2026-12-15T09:42:50Z

You are the next agentic work session for **CRASH-REBOUND-STRATEGY**.
**Do not explore, re-plan, or invent campaigns.** Follow steps 0–4 IN ORDER.
Evidence chain is complete (`scripts/session_gate.py` → 21/21 checks passed,
Phase O `2026-11-13T23:38:47Z`; `scripts/verify_campaign_evidence.py` →
4/4 PASS; `scripts/probe_hyperliquid_blocker.py` → BLOCKED, 3,796/6,792
bars served, 2,996 missing). Power sensitivity:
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
Never `/tmp/crs-venv` (B1). While C25 runner is ALIVE, ALL session python
is `nice -n 19`. Never kill/relaunch/duplicate an ALIVE runner.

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

### STEP 2B — While runner ALIVE (probe = NONE_RUNNER_ALIVE)
Heavy work = 2A + ONE successor-readiness pass + wakeup. NOT free-exit audits:
```bash
nice -n 19 bash scripts/check_c25_anchor.sh
nice -n 19 bash scripts/eta_c25.sh
for f in scripts/*.sh; do bash -n "$f" || echo "BASHN FAIL $f"; done
nice -n 19 .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/session_gate.py
nice -n 19 env PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py
```
Then: stall verdict from probe (only `INVESTIGATE_*` ⇒ `status_c25.sh`+ps,
never kill on age alone); arm wakeup ≤55m (probe `wake_after`); refresh
LIVE STATE only on branch/verdict/cell change or age ≥55m (B2 anti-churn);
end cleanly. No busy-wait sleeps. No C26+ launch, no campaign CPU.

### STEP 3 — Probe-driven branches (exactly one ACTION per probe)
- `RESUME_C25`: launch once —
  `background_process start command="bash scripts/run_c25_durable.sh" persistent=true`
  then `bash scripts/status_c25.sh`, arm wakeup, refresh LIVE STATE, end.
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
- Ending ALIVE-branch session without 2A verdict quoted in LIVE STATE
- Killing/relaunching/duplicating ALIVE runner; stealing CPU (no nice -n 19)
- Relabeling OKX/partial/ironflow-283d as Hyperliquid evidence; fabricating data
- Lowering floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata)
- Repeated glob-audit churn with no oracle verdict, cell change, or fix (B2)
- Overwriting HANDOFF from a stale copy, or dropping PRESERVE tokens (B6–B8)

### BINDING EVIDENCE
- `session_gate.py` → 21/21 checks passed (Phase O `2026-11-13T23:38:47Z`)
- `verify_campaign_evidence.py` → 4/4 evidence verified (`mode: blocked`)
- `probe_hyperliquid_blocker.py` → BLOCKED: 3,796/6,792 bars, 2,996 missing
- C5-T2 v2 request OPEN: `research_state/operator_archive_request_20261114T221003Z.json`
- Power: `POWER_FLOOR_UNREACHABLE_ON_ACHIEVABLE_DATA` (best P(N≥target)=0.4151)

**The heavy work IS steps 1+2A every session, the probe cascade in step 3,
and the step-4 pipeline on archive arrival. A plan instead = FAILED.**

---

## LIVE STATE — single snapshot, re-derived 2026-12-15T09:42:50Z
- **Probe ACTION: NONE_RUNNER_ALIVE** (2026-12-15T09:42:50Z); C25+C26 PENDING
- **ANCHOR: OK** — cost_base reproduces C24 d15 exactly; C25 safe to continue
- **C25 progress: 7 real cells remaining** (49/56); 8 UNAVAILABLE_FUNDING skipped
- **In-flight: cost_stress_mexc_2024**; 17 perm chunks; newest chunk age 7m
- **STALL verdict: NOT_STALLED_WORKERS_BUSY** (workers_busy=4, last ckpt 131m)
- **ETA at 09:41Z: ~9.8h median / 15.1h conservative** (eta_c25.sh — re-probe)
- **Pacing: wake_after=55m** (>6 cells left; CI cron is durable scheduler)
- **Archive oracle 2026-12-15T09:43Z: ARCHIVE_ABSENT** — no
  `hyperliquid_1h_full_20231220_20260928` in archives/ or cache/ (B3 check run)
- **check_archive_readiness.py: READY** — full-window C5-T2 v2 pipeline
  scripts/flags OK, archive still ABSENT (artifact 2026-12-15T09:42:08Z)
- **session_gate.py: 21/21 checks PASS** (Phase O `2026-11-13T23:38:47Z`)
- **verify_campaign_evidence.py: 4/4 PASS**, hyperliquid_blocker `mode: blocked`
  (3796/6792 bars, 2996 missing, earliest served 2026-04-23T20:00:00Z)
- **C5-T2 operator archive: OPEN/ABSENT** — 1,013.2d, 24,319 bars/sym, ≥24 syms
- **C6 (C6-T1): COMPLETE** — `campaign_results_real_okx_multiyear` verifier PASS
  (post-B6-fix re-run this session), keep `campaign_results_real_okx_multiyear` intact
- **C26–C32: BLOCKED on C25** — strict order via probe cascade (step 3)
- **Hyperliquid partial/ironflow-283d: NOT_EVIDENCE** — never relabel (B5)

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
2. **API retention** — 3,796/6,792 bars served; 2,996 early bars missing.
3. **Power floor** — unreachable on achievable data; 1,013.2d window binds.
4. **C25 CPU saturation** — 4 workers ~9.8h ETA; nice -n 19, never add CPU work.
5. **Single-writer handoff** — Step-0 md5 + pre-write re-read + forward-only merge (B8).

## COMPLETION CONTRACT
COMPLETE iff ALL: (1) probe run + ACTION branch executed exactly; (2) 2A
oracle verdict quoted in LIVE STATE; (3) ALIVE-branch 2B pass done once (or
step-3 launch/fix confirmed); (4) session_gate → 21/21 checks passed +
verify_campaign_evidence → 4/4; (5) this file refreshed in-place, fresh UTC.

**END OF HANDOFF — 2026-12-15T09:42:50Z**
