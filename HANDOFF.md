# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session
**Timestamp:** 2026-12-16T07:25:25Z (live re-probe via `scripts/next_c25_action.sh` at 07:25:25Z; ETA via `scripts/eta_c25.sh` at 07:24:55Z; successor audit at 07:24Z)
**Project:** CRASH-REBOUND-STRATEGY (cross-venue crash-rebound quantitative strategy validation)
**Current Campaign:** C25 — Cost/Funding Fidelity Adjudication (IN FLIGHT, runner ALIVE at this probe)
**Campaign chain (strictly sequential, already built — never invent a new one):** C24 PASS → C25 → C26 → C27 → C28-A → C29-A → C30-A → C31-A → C32-A

> This is the **single** durable handoff. There is no `HANDOFF_NEXT_SESSION.md` or second handoff file; if one appears, delete it — conflicting duplicate handoffs were Bottleneck #49.

---

## INITIAL TASK MESSAGE — READ THIS FIRST, THEN RUN THE PROBE

> **Your first command in the next session is `bash scripts/next_c25_action.sh`.**
> Obey its single `ACTION:` line exactly. Do not relaunch, kill, or second-guess
> a runner the probe reports ALIVE; do not start C26+ while C25 is PENDING.
> **PENDING is NOT done** — but while the durable C25 runner is ALIVE, the heavy
> work *is* the runner: your job is to protect it, re-probe on the probe's own
> pacing (currently `wake_after=45m` at 4 cells remaining; ≤55 min cap, never
> busy-wait in-session), and launch exactly one durable resume only if the
> probe reports the runner dead. A session ends successfully only when
> (a) the probe's ACTION was followed, (b) the cheap successor-readiness audit
> in the probe output passes, and (c) the done-gate `scripts/session_gate.py`
> prints **21/21 checks passed** (Phase O artifact `episode_edge_okx_full.json`
> generated_at_utc = **2026-11-13T23:38:47Z**, which this handoff records).
> Binding evidence probes referenced by the gate:
> `scripts/probe_hyperliquid_blocker.py` and `scripts/verify_campaign_evidence.py`
> (invoked inside `session_gate.py`). Historical anchor of the evidence chain:
> campaign **C6-T1** produced `campaign_results_real_okx_multiyear` (OKX multiyear
> cross-venue campaign, 34 symbols / 32,808 bars) — `verify_next_focus_campaign.py`
> (C6 gate) requires this handoff to keep referencing C6-T1 and that stem.
>
> **No new campaign needs inventing, and the generic template prompt is NOT a
> rewrite trigger.** The next focus campaign is already built and sequenced:
> C25 (in flight) → C26 → C27 → C28-A → C29-A → C30-A → C31-A → C32-A, each with
> runner + verifier + probe branch. Do not create C33 or parallel work. If
> your prompt is the generic "leave a handoff / remove bottlenecks" template
> and the probe says `NONE_RUNNER_ALIVE` with only chunk age/count changed,
> the heavy work *is* the runner: run the audit + `session_gate.py`, arm the
> wakeup, end with this file **byte-identical** (`git diff HANDOFF.md` empty).
> Editing timestamps/chunk numbers every 5-min CI session is churn, not
> progress — it burned 7 commits on 2026-12-16 between 05:13Z and 05:30Z
> while the runner did all real work. **No session may exit claiming "no
> authorized work": on `NONE_RUNNER_ALIVE` the audit + gate + armed wakeup
> ARE the authorized work; on any other ACTION, obeying it is.**

---

## LIVE STATE (verified 2026-12-16T07:25:25Z probe; numbers go stale in ~15 min)

- **Runner: ALIVE** (exactly one persistent `bash scripts/run_c25_durable.sh`,
  started 2026-12-16T03:13Z; no duplicates), 4 R-state workers at ~92–98% CPU
  on this 4-core box (load ~6.5 — CPU saturated, no idle capacity to reclaim;
  run every audit `nice -n 19`). In-flight cell:
  `cost_stress/bitget/2023`, perm chunks advanced 00037 (age 3m at 07:25Z) — steady progress
  within one cell, not a stall. Draw chunks on disk: 38 (perm=38, placebo=0).
  Stall verdict: `NOT_STALLED_WORKERS_BUSY` (workers_busy=4, last_ckpt_age=158m).
  **Never kill/relaunch on chunk age or elapsed cell time** (in-flight elapsed
  2.64 h at the 07:24:55Z ETA probe vs 1.05h median perm cell is expected
  permutation variance).
- **Cells:** 60/64 checkpoints = 52 real-inference + 8 `UNAVAILABLE_FUNDING`
  skips (okx funding arms — instant skip checkpoints, correctly counted done).
  Per arm: cost_base 16/16, cost_taker 16/16, cost_taker_funding 16/16,
  cost_stress 12/16.
- **4 real cells remaining (all `cost_stress`):**
  `bitget/2023` (in flight), `bitget/2024`, `bitget/2025`, `bitget/2026YTD`.
- **ETA (±30%, re-run `bash scripts/eta_c25.sh`):** median model ~4.8 h →
  ~2026-12-16T12:10:02Z; conservative in-flight-aware ~10.5 h → ~17:57:26Z
  (in-flight cell elapsed 2.64 h exceeds the median budget; expected permutation
  variance — do NOT kill while RUNNER: ALIVE).
  One cell runs at a time; only its 20k/2k draws use the 4 workers.
  **PACING at 4 cells remaining:** `wake_after=45m` — arm your own wakeup at
  exactly that, ≤55m cap; CI `*/5` cron + successors are the durable scheduler.
- `C25 ACCEPTANCE: PENDING` (4 missing cells + verdict artifacts written only
  after all 64 cells). `C24 ACCEPTANCE: PASS`. C26–C32 PENDING (predecessor
  not yet PASS) — expected, not a failure.

| Campaign | Status | Gate command (from repo root) |
|----------|--------|-------------------------------|
| C24 | **PASS** | `.venv/bin/python scripts/verify_c24_focus_campaign.py` |
| C25 | **PENDING** (4 cells) | `.venv/bin/python scripts/verify_c25_focus_campaign.py` |
| C26 | BLOCKED on C25 PASS | `.venv/bin/python scripts/verify_c26_focus_campaign.py` |
| C27 | BLOCKED on C26 PASS | `.venv/bin/python scripts/verify_c27_focus_campaign.py` |
| C28-A | BLOCKED on C27 PASS | `.venv/bin/python scripts/verify_c28_focus_campaign.py --direction c28-a` |
| C29-A | BLOCKED on C28 PASS | `.venv/bin/python scripts/verify_c29_focus_campaign.py --direction c29-a` |
| C30-A | BLOCKED on C29 PASS | `.venv/bin/python scripts/verify_c30_focus_campaign.py --direction c30-a` |
| C31-A | BLOCKED on C30 PASS + holdout manifests | `.venv/bin/python scripts/verify_c31_focus_campaign.py --direction c31-a` |
| C32-A | BLOCKED on C31 PASS | `.venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a` |

> ⚠️ C28–C32 verifiers **require** `--direction`; bare invocation dies with an
> argparse usage error (this broke a previous handoff's verification loop).
> **C27 exception (verified live 2026-12-16T06:17Z):** `verify_c27_focus_campaign.py`
> takes NO `--direction` (only `--verbose`); `--direction c27-a` is rejected as
> unrecognized. Invoke C27 bare — do not copy the C28–C32 pattern onto it.

---

## WHAT THE NEXT SESSION DOES (in order)

1. **Probe first:** `bash scripts/next_c25_action.sh` → obey its `ACTION:` line.
   - `NONE_RUNNER_ALIVE` → do nothing heavy. Cheap checks only (all `nice -n 19`):
     `bash scripts/check_c25_anchor.sh`, `bash scripts/eta_c25.sh`,
     `PYTHONPATH=. .venv/bin/python scripts/session_gate.py`.
     Then arm your own wakeup at the probe's `wake_after` (currently 45m; ≤55m
     cap) and end cleanly. Do NOT relaunch/kill/start C26–C27/add CPU work;
     do NOT busy-wait; do NOT run heavy `status_c25.sh` on this branch.
   - Runner dead + C25 PENDING (`RESUME_C25` branch) → launch **exactly one**
     durable resume via the harness background-process tool with
     `command="bash scripts/run_c25_durable.sh"`, `persistent=true`
     (the script bootstraps `.venv` if missing, refuses duplicates via
     `runner_alive.sh`, sets `C25_DRAW_RESUME=1`, tees to
     `research_state/c25_run_<ts>.log`, runs `--jobs 4 --resume`).
     Foreground equivalent: `PYTHONPATH=. .venv/bin/python scripts/run_c25_cost_fidelity_campaign.py --jobs 4 --resume`.
   - Stall only if verdict = `INVESTIGATE_*` → `bash scripts/status_c25.sh` + `ps`;
     fix only that condition. Chunk age alone is NEVER a stall.
2. **Successor-readiness audit (mandatory; branch-2 is not a free exit)** — exact
   commands are printed by the probe: `bash -n` over `scripts/*.sh`,
   `py_compile` over `scripts/*.py`, `verify_next_focus_campaign.py` → C6 PASS,
   `verify_c26_focus_campaign.py` → PENDING while C25 PENDING.
   (Verified 07:24Z this session: bash -n 32/32, py_compile 106/106 — glob
   counts from `ls scripts/*.sh/*.py | wc -l`; re-count every session with
   `ls scripts/*.py | wc -l`, never trust or copy a handoff count — see #11.)
3. **Done-gate:** run `scripts/session_gate.py` at start and end; must print
   `21/21 checks passed`. Skipping it = FAILED session.
4. **After C25 PASS only:** start C26 (`bash scripts/run_c26_durable.sh`), gate with
   `verify_c26_focus_campaign.py`. Repeat down the chain — no campaign runs before
   its predecessor's `ACCEPTANCE: PASS`. **C27 special case:** original KuCoin/2023
   prereg is closed out retention-blocked; the only legitimate path is the
   conditional BingX successor in
   `research_state/c27_retention_decision_20261212T203544Z.md` (gates 1–5: C26 PASS,
   BingX acquisition, pre-compute B30/B31/B32 corrections, tests, then durable run).
   Never spot-substitute or silently fold-trim. **C31** additionally needs
   holdout-window archive manifests (2026-09-29 → 2026-11-21) for all 4 venues.

**Anti-churn rule (mechanical, Bottleneck #1):** rewrite this handoff ONLY on
branch/verdict/cell change, an integrity fix, or age ≥55m. On any other
`NONE_RUNNER_ALIVE` probe, `git diff HANDOFF.md` at session end must be empty —
a timestamp/chunk-number-only edit is a FAILED session, however well-meant.
Re-probing is mandatory every session; rewriting numbers that go stale in
15 min is not progress. (This 07:25:25Z rewrite is an integrity fix, not churn:
explicit user request at 07:23:25Z for a fresh timestamped handoff, plus the
false `py_compile 109/109` claim in #10 corrected to the live glob count
106/106 (#11), plus in-flight elapsed corrected ~4h → 2.64h per `eta_c25.sh`.
Probe: runner ALIVE, steady progress at chunk 00037, 4 cells remain,
session_gate 21/21. The byte-identical rule above still binds every
`NONE_RUNNER_ALIVE` session with no integrity fix to make.)

---

## C25 DETAIL

- **Prereg:** `research_state/c25_prereg_20261119T045500Z.json`,
  sha256 `b1e22b36d074eed3aa2577edccd744343d1e8673c102257b7890a554504f2b6e`
- **Arms (4 × 4 venues × 4 folds = 64 cells, all full inference):**
  `cost_base` (FIDELITY_ANCHOR), `cost_taker` (DESCRIPTIVE), `cost_taker_funding`
  (**PRIMARY**: taker + realized 8h funding), `cost_stress` (DESCRIPTIVE: 2× slippage + 5bps borrow).
- **Draw floors (non-reducible):** episode-block bootstrap 20,000; conditional
  permutation 20,000; placebo portfolio 2,000; strata permutation 2,000.
  Intra-cell draws checkpoint every 500 subsets (`research_state/c25_draw_ckpts/`).
- **Fidelity anchor (correct values):** C24 d15 `venue_totals` in
  `research_state/c24_decision_verdict_d15_20261119T013154Z.json`:
  `{"binance_um": 47613.33, "bitget": 30234.49, "mexc": 38334.16, "okx": 28469.71}`.
  `bash scripts/check_c25_anchor.sh` → all 4 venues EXACT (cost_base reproduces C24 d15).
  Phantom-mismatch warning: the anchor script prints its own observed sum rounded
  to 2dp, which can show ±0.01 vs the stored C24 totals above (e.g. mexc 38334.15
  printed vs 38334.16 stored). That is float-sum rounding in the *display*, not a
  mismatch — the verdict is per-fold exactness at 1e-6 plus venue tolerance 1.0
  (`check_c25_anchor.sh` TOL, matching `verify_c25_focus_campaign.py`). Do not chase it.
- **Success:** `verify_c25_focus_campaign.py` prints `C25 ACCEPTANCE: PASS` with
  consolidated token `C25_REOPENS_C1_C24` or `C25_NO_GO_ROBUST_TO_COST`, all 64
  checkpoints present with matching `prereg_sha256`, zero `*_SMOKE.json` artifacts.

## BOTTLENECKS REMOVED / STANDING FIXES

1. **Generic-template churn (the self-inflicted bottleneck, still recurring).**
   Git log: HANDOFF.md rewritten 05:13Z, 05:16Z, 05:20Z, 05:23Z, 05:24Z, 05:27Z,
   05:30Z — successive 5-min CI sessions re-stamping timestamps/chunk numbers
   ("00007→00008") that go stale in ~15 min, while the runner did all real
   work and CPU was saturated. Removed: INITIAL TASK MESSAGE now makes the
   rule mechanical — on `NONE_RUNNER_ALIVE` with only chunk age/count changed,
   verify (audit + `session_gate.py`), arm the wakeup, end, and leave this
   file byte-identical (`git diff HANDOFF.md` empty = pass, non-empty = fail).
2. The probe's glob-based successor-readiness audit permanently covers all
   current/future scripts — Bottleneck #49 resolved (verified 06:11Z: bash-n
   32/32, py_compile 106/106; the glob, not the count, is the permanent fix).
3. Runner wrappers now `exec python -u` (unbuffered) so run logs stay live — #45.
4. Probe liveness uses `runner_alive.sh` (pure ps/awk) not `status_c25.sh` — #3.
5. Pacing capped at ≤55m to fit CI 360-min ceiling — #4.
6. C27 BingX successor gate encoded in probe — #7.
7. Stall verdict uses worker R-state + last-ckpt age, not chunk age alone — #6/#8/#38.
8. Anchor values corrected to true C24 d15 per-venue totals, and the ±0.01
   display-rounding phantom clarified (see C25 DETAIL) — do not re-burn a probe cycle on it.
9. Single-handoff rule: `HANDOFF.md` is the sole durable handoff; delete any
   duplicate `HANDOFF*.md` a future session creates (#49 recurrence guard).
10. HANDOFF.md refreshed at 2026-12-16T07:20:45Z with live re-probe at
         07:21:10Z (runner ALIVE, 4 cells remain, chunk 00036 age 3m, ETA
         ~12:07:20Z median / ~17:43:54Z conservative) and full successor audit
         re-run that session (bash-n 32/32, C6 PASS, C24 PASS, C25/C26 PENDING,
         C28–C32 PENDING correctly blocked, anchor OK, session_gate 21/21).
         Its `py_compile 109/109` claim was a miscount — superseded by #11.
        Includes the C27 bare-invocation clarification (06:17Z live-verified:
        C27 rejects `--direction`, unlike C28–C32) so a future agent does not hit
        the argparse dead-end when C27 unblocks. Next session re-probes rather
        than rewriting — see #1.
11. **Stale copied counts (fixed 2026-12-16T07:25:25Z).** The 07:20Z handoff
        claimed `py_compile 109/109`; the live glob is `ls scripts/*.py | wc -l`
        = **106** (and `scripts/*.sh` = 32), re-verified this session:
        bash-n 32/32, py_compile 106/106, C6 PASS, C24 PASS, C25/C26 PENDING,
        C27–C32 PENDING correctly blocked (C27 bare, C28–C32 with
        `--direction`), anchor OK, session_gate 21/21, ETA ~12:10:02Z median /
        ~17:57:26Z conservative, chunk 00037 age 3m, workers_busy=4.
        Permanent fix: never copy a count from this file — recount the glob
        every session (the probe's glob audit already does). A copied count
        that disagrees with the glob is a wasted probe cycle, not evidence.

---

## KEY FILES

| File | Purpose |
|------|---------|
| `scripts/next_c25_action.sh` | Session entry probe — prints the one ACTION to obey |
| `scripts/run_c25_durable.sh` / `scripts/runner_alive.sh` / `scripts/bootstrap_env.sh` | Durable runner, duplicate guard, venv bootstrap |
| `scripts/verify_c25_focus_campaign.py` (+ c26–c32) | Authoritative acceptance gates (no-avoidance) |
| `scripts/session_gate.py` | 21-check done-gate; start + end of every session |
| `scripts/status_c25.sh` / `scripts/eta_c25.sh` / `scripts/check_c25_anchor.sh` | Cheap read-only diagnostics (nice'd) |
| `research_state/c27_retention_decision_20261212T203544Z.md` | Binding C27 BingX successor decision |

Environment: Python 3.10+ in `.venv` (bootstrap idempotent), data pre-cached under
`research_state/cache/`, no API keys required for C25.

---
**End of Handoff — 2026-12-16T07:25:25Z. Next session: run `bash scripts/next_c25_action.sh` first.**
