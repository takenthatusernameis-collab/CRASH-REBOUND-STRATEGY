# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session
**Timestamp:** 2026-12-16T08:25:49Z (live probe via `scripts/next_c25_action.sh` at 08:25:49Z; ETA via `scripts/eta_c25.sh` at 08:28:18Z; successor audit + gate 21/21 at 08:29Z)
**Project:** CRASH-REBOUND-STRATEGY (cross-venue crash-rebound quantitative strategy validation)
**Current Campaign:** C25 — Cost/Funding Fidelity Adjudication (IN FLIGHT, runner ALIVE at last probe)
**Campaign chain (strictly sequential, already built — never invent a new one):** C24 PASS → C25 → C26 → C27 → C28-A → C29-A → C30-A → C31-A → C32-A

> This is the **single** durable handoff. `HANDOFF_20261216T072636Z.md` was deleted
> 2026-12-16T07:32Z (see CONFLICT ADJUDICATED below — Bottleneck #51). If any second
> `HANDOFF*.md` appears, delete it and re-run `scripts/session_gate.py`; duplicates
> fail the gate by design.

---

## INITIAL TASK MESSAGE — READ THIS FIRST, THEN RUN THE PROBE

> **Your first command in the next session is `bash scripts/next_c25_action.sh`.**
> Obey its single `ACTION:` line exactly. Do not relaunch, kill, or second-guess
> a runner the probe reports ALIVE; do not start C26+ while C25 is PENDING.
> **PENDING is NOT done** — while the durable C25 runner is ALIVE, the heavy
> work *is* the runner: protect it, run the mandatory audit below, and re-probe
> on the probe's own pacing (`wake_after` printed live; 45m at 4 cells
> remaining; ≤55 min cap, never busy-wait in-session). Launch exactly one
> durable resume only if the probe reports the runner dead. A session ends
> successfully only when (a) the probe's ACTION was followed, (b) the
> successor-readiness audit passes, and (c) `scripts/session_gate.py` prints
> **21/21 checks passed** (Phase O artifact `episode_edge_okx_full.json`
> generated_at_utc = **2026-11-13T23:38:47Z**, recorded here for the gate).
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
> durable runner + verifier; `scripts/next_c25_action.sh` is the authoritative
> cascade across all of them. Do not create C33 or parallel work. If your prompt
> is the generic "leave a handoff / remove bottlenecks" template and the probe
> says `NONE_RUNNER_ALIVE` with only chunk age/count changed, the heavy work
> *is* the runner: run the audit + `session_gate.py`, arm the wakeup, end with
> this file **byte-identical** (`git diff HANDOFF.md` empty). Editing
> timestamps/chunk numbers every 5-min CI session is churn, not progress.
> **No session may exit claiming "no authorized work": on `NONE_RUNNER_ALIVE`
> the audit + gate + armed wakeup ARE the authorized work; on any other
> ACTION, obeying it is.**

---

## ⚠️ CONFLICT ADJUDICATED 2026-12-16T07:31Z (Bottleneck #51 — read before trusting any other summary)

A duplicate `HANDOFF_20261216T072636Z.md` (07:26:36Z) claimed **"C25 COMPLETE"**
and ordered an immediate foreground C26 launch. **That claim is false as a
campaign verdict** and the file is deleted. Ground truth at 07:31:44Z probe:
runner ALIVE (4 workers R-state, ~90% CPU each), `C25 ACCEPTANCE: PENDING`
(4 missing `cost_stress/bitget` cells; consolidated verdict written only
after all 64 cells), `C26 ACCEPTANCE: PENDING` ("no C26 cell may run until
C25 completes"), session_gate 20/21 solely on the duplicate-handoff check.

What the duplicate got *half-right* — the **per-arm** PRIMARY verdict already
exists (`research_state/c25_decision_verdict_cost_taker_funding_20261119T045500Z.json`,
token `C25_NO_GO_ROBUST_TO_COST`): pooled CI95 **[-30,262,211.99, -25,950,427.33]**,
observed -28,286,111.02, prob>0 = 0.0, **0/12 funded folds positive** (OKX folds
are `UNAVAILABLE_FUNDING`, excluded — not "0/4 venues"), all 12 BH q-values 1.0.
Contrast FIDELITY_ANCHOR `cost_base`: CI95 [+117,408.41, +173,074.50], 12/16
folds / 4/4 venues positive. So funding costs destroy the anchor edge **in
that arm**, but C25 acceptance stays PENDING until `cost_stress` finishes and
the consolidated verdict (token `C25_REOPENS_C1_C24` or
`C25_NO_GO_ROBUST_TO_COST`) is written and verified. A per-arm token is not
campaign PASS. Do not launch C26 on it.

---

## LIVE STATE (verified 2026-12-16T08:25:49Z probe; re-probe before trusting counts — numbers age ~15 min)

- **Runner: ALIVE** (exactly one persistent `bash scripts/run_c25_durable.sh`,
  started 2026-12-16T03:13Z; no duplicates), 4 R-state workers ~87–98% CPU on
  this 4-core box (CPU saturated; run every audit `nice -n 19`). In-flight:
  `cost_stress/bitget/2024` (perm chunks 00000–00005 on disk, elapsed 0.67h since last ckpt); `cost_stress/bitget/2023` just completed (cell ckpt written); draw chunks on
  disk 6 (perm=6, placebo=0). Stall verdict: `NOT_STALLED_WORKERS_BUSY`
  (workers_busy=4). **Never kill/relaunch on chunk age or
  elapsed cell time** (in-flight elapsed 0.67h vs 1.05h median perm cell = expected variance).
- **Cells:** 53/64 checkpoints = 53 real-inference + 8 `UNAVAILABLE_FUNDING`
  skips (okx funding arms). Per arm: cost_base 16/16, cost_taker 16/16,
  cost_taker_funding 16/16, cost_stress 13/16.
- **3 real cells remaining (all `cost_stress`/bitget):**
  `bitget/2024` (in flight), `bitget/2025`, `bitget/2026YTD`.
- **ETA (±30%, re-run `bash scripts/eta_c25.sh`):** median 3.6h → ~2026-12-16T12:02:09Z; last completed `cost_stress/bitget/2023` (then `mexc/2025`, `mexc/2026YTD`).
  One cell at a time; only its 20k/2k draws use the 4 workers.
  **PACING at 3 cells:** `wake_after=45m` — arm your wakeup at the probe's
  printed value, ≤55m cap; CI `*/5` cron (`.github/workflows/main.yml`) +
  successors are the durable scheduler.
- `C24 ACCEPTANCE: PASS`. C27 BingX cache: **absent** at 08:29Z
  (`research_state/cache/bingx_1h_*` — expected until C26 PASS; see C27 below).

| Campaign | Status at 07:31Z probe | Gate / launch (probe is authoritative if anything differs) |
|----------|-------------------------|--------------------------------------------------------------|
| C24 | **PASS** | `.venv/bin/python scripts/verify_c24_focus_campaign.py` |
| C25 | **PENDING** (4 cells) | verify bare: `verify_c25_focus_campaign.py`; launch only on dead-runner branch: `bash scripts/run_c25_durable.sh` (persistent) |
| C26 | BLOCKED on C25 PASS | `bash scripts/run_c26_durable.sh`; verify bare: `verify_c26_focus_campaign.py` |
| C27 | BLOCKED on C26 PASS + BingX gates 1–5 | verify **bare** (NO `--direction`): `verify_c27_focus_campaign.py`; launch `bash scripts/run_c27_durable.sh` only after gates |
| C28-A | BLOCKED on C27 PASS | `bash scripts/run_c28_durable.sh --direction c28-a`; verify `--direction c28-a` |
| C29-A | BLOCKED on C28 PASS | `bash scripts/run_c29_durable.sh --direction c29-a`; verify `--direction c29-a` |
| C30-A | BLOCKED on C29 PASS | `bash scripts/run_c30_durable.sh --direction c30-a`; verify `--direction c30-a` |
| C31-A | BLOCKED on C30 PASS + holdout manifests | `bash scripts/run_c31_durable.sh --direction c31-a`; verify `--direction c31-a` |
| C32-A | BLOCKED on C31 PASS | `bash scripts/run_c32_durable.sh --direction c32-a`; verify `--direction c32-a` |

> ⚠️ `--direction` forms above are live-verified (`--help`, 07:32Z): C27 takes
> only `--verbose` (bare), C28+ **require** `--direction {cXX-a,...}`. The
> deleted duplicate omitted `--direction` for C28/C29 and routed launches
> through foreground python — both wrong; always launch via the durable
> wrapper through the harness background-process tool (`persistent=true`)
> when the probe emits `LAUNCH_*` / `RESUME_C25`.

---

## WHAT THE NEXT SESSION DOES (in order — the no-avoidance contract)

1. **Probe first:** `bash scripts/next_c25_action.sh` → obey its `ACTION:` line.
   - `NONE_RUNNER_ALIVE` (and `NONE_C26…C32_RUNNER_ALIVE` when reached) → do
     nothing heavy. Cheap checks only (all `nice -n 19`):
     `bash scripts/check_c25_anchor.sh`, `bash scripts/eta_c25.sh`,
     `PYTHONPATH=. .venv/bin/python scripts/session_gate.py`. Then arm your
     wakeup at the probe's `wake_after` (≤55m cap) and end cleanly. Do NOT
     relaunch/kill/start successors/add CPU work; do NOT busy-wait.
   - Runner dead + C25 PENDING (`RESUME_C25`) → launch **exactly one** durable
     resume: background-process `command="bash scripts/run_c25_durable.sh"`,
     `persistent=true` (Bootstraps `.venv`, refuses duplicates via
     `runner_alive.sh`, `C25_DRAW_RESUME=1`, tees `research_state/c25_run_<ts>.log`,
     `--jobs 4 --resume`). Then `bash scripts/status_c25.sh`.
   - Stall only if verdict = `INVESTIGATE_*` → `bash scripts/status_c25.sh` +
     `ps`; fix only that condition. Chunk age alone is NEVER a stall.
   - `P0_STOP_ANCHOR_MISMATCH` → stop, record evidence, fix cause, resume once.
   - `FIX_Cxx_INTEGRITY` → fix only the failing integrity condition; never
     force PASS, never edit a prereg, never relax draw floors.
   - `LAUNCH_C26…LAUNCH_C32` → launch that stage's durable wrapper
     (`persistent=true`, exact form in table above), then its `status_cXX.sh`.
     `ACQUIRE_C27_BINGX_DATA_FIRST` → execute gates 1–4 of
     `research_state/c27_retention_decision_20261212T203544Z.md` in order
     (BingX fetch modeled on MEXC template, verified universe from
     coverage/provenance only, one pre-compute change-set B30/B31/B32 +
     tests), never compute, never spot-substitute, never trim folds silently.
2. **Successor-readiness audit (mandatory on every NONE branch; skipping =
   FAILED session):** `for f in scripts/*.sh; do bash -n "$f" || echo FAIL $f; done`;
   `nice -n 19 .venv/bin/python -m py_compile scripts/*.py && echo PYCOMPILE_OK_ALL`;
   `verify_next_focus_campaign.py` → C6 PASS; `verify_c26_focus_campaign.py` →
   PENDING while C25 PENDING. Recount globs live (`ls scripts/*.sh | wc -l` =
   32 and `ls scripts/*.py | wc -l` = 106 at 07:32Z; bash-n + py_compile all
   passed then) — never copy a count from this file into evidence.
3. **Done-gate:** `scripts/session_gate.py` at start and end; must print
   `21/21 checks passed`. Skipping it = FAILED session.
4. **After each predecessor `ACCEPTANCE: PASS` only:** take the probe's next
   `LAUNCH_*` branch down the chain to C32-A. No campaign runs before its
   predecessor PASSes (PASS = integrity acceptance — it may carry a strategy
   `*_NO_GO_*` token; that is still PASS and the queue still continues to
   conclusively document failure/success on every fidelity axis). **C31**
   additionally needs holdout-window archive manifests (2026-09-29 →
   2026-11-21) for all 4 venues before compute. At C32-A PASS the probe emits
   `CASCADE_COMPLETE_REVERIFY`: re-run gate + C6 verifier +
   `verify_campaign_evidence.py`, refresh this file, relaunch nothing.

**Forbidden exits (any one = failed session):** claiming "no authorized work"
on a NONE branch without audit+gate+wake; idling/busy-waiting; reducing draw
floors (20k bootstrap / 20k permutation / 2k placebo / 2k strata);
zero-filling unavailable funding; editing preregs or the frozen C24/C25
signal; substituting spot for perp or KuCoin for the BingX successor;
launching a successor early or in parallel; foreground-python bypass of a
durable wrapper; relaunching a finished campaign; killing an ALIVE runner on
age/elapsed alone; creating a second handoff or a C33; timestamp-only churn.

**Anti-churn rule (mechanical):** rewrite this handoff ONLY on
branch/verdict/cell change, an integrity fix, or age ≥55m. On any other
`NONE_RUNNER_ALIVE` probe, `git diff HANDOFF.md` at session end must be empty.
(This 07:32:58Z rewrite is an integrity fix: explicit user request at
07:31:29Z for a fresh timestamped single handoff, the false-complete
duplicate deleted, its one true per-arm finding salvaged above, and successor
command forms corrected. The byte-identical rule still binds every later
`NONE_RUNNER_ALIVE` session with no integrity fix to make.)

---

## C25 DETAIL

- **Prereg:** `research_state/c25_prereg_20261119T045500Z.json`,
  sha256 `b1e22b36d074eed3aa2577edccd744343d1e8673c102257b7890a554504f2b6e`
- **Arms (4 × 4 venues × 4 folds = 64 cells, all full inference):**
  `cost_base` (FIDELITY_ANCHOR), `cost_taker` (DESCRIPTIVE), `cost_taker_funding`
  (**PRIMARY**: taker + realized 8h funding; per-arm verdict already written —
  see adjudication box), `cost_stress` (DESCRIPTIVE: 2× slippage + 5bps borrow;
  in flight).
- **Draw floors (non-reducible):** episode-block bootstrap 20,000; conditional
  permutation 20,000; placebo portfolio 2,000; strata permutation 2,000.
  Intra-cell draws checkpoint every 500 subsets (`research_state/c25_draw_ckpts/`).
- **Fidelity anchor (correct values):** C24 d15 `venue_totals` in
  `research_state/c24_decision_verdict_d15_20261119T013154Z.json`:
  `{"binance_um": 47613.33, "bitget": 30234.49, "mexc": 38334.16, "okx": 28469.71}`.
  `bash scripts/check_c25_anchor.sh` → all EXACT. Its printed 2dp sum can show
  ±0.01 vs stored totals (float-sum display rounding) — verdict is per-fold
  exactness at 1e-6 plus venue tolerance 1.0. Do not chase the phantom.
- **Success:** `verify_c25_focus_campaign.py` prints `C25 ACCEPTANCE: PASS`
  with consolidated token `C25_REOPENS_C1_C24` or `C25_NO_GO_ROBUST_TO_COST`,
  all 64 checkpoints with matching `prereg_sha256`, zero `*_SMOKE.json`.

## BOTTLENECKS REMOVED / STANDING FIXES

1. **#51 Duplicate false-complete handoff (this session):** deleted
   `HANDOFF_20261216T072636Z.md`; salvaged its true per-arm PRIMARY numbers
   into the adjudication box with the OKX-unavailable correction; corrected
   its C28/C29 `--direction` omissions, C27 BingX gating, and foreground
   launches. Effect: session_gate handoff check passes again (was 20/21).
   Permanent guard already in `session_gate.py:981-983`: exactly
   `['HANDOFF.md']` may match `HANDOFF*.md`.
2. **Generic-template churn:** successive 5-min sessions once re-stamped
   timestamps/chunk numbers (7 HANDOFF commits 05:13–05:30Z) while the runner
   did all real work. Removed by the mechanical anti-churn rule above
   (empty `git diff HANDOFF.md` on NONE branches = pass).
3. Probe glob audit permanently covers all current/future scripts (#49);
   runner wrappers `exec python -u` (#45); liveness via `runner_alive.sh`
   pure ps/awk (#3); pacing ≤55m fits the 360-min CI ceiling (#4); stall =
   R-state workers + last-ckpt age, never chunk age alone (#6/#8/#38);
   C27 BingX successor encoded in probe (#7); NONE successor branches carry
   the same mandatory audit+gate+wake as branch-2 (#50). Probe header items
   1–15 in `scripts/next_c25_action.sh` are the full fix log — obey the probe.
4. Stale copied counts/phantom anchor ±0.01 display rounding: recount globs
   and trust the anchor verdict line, never copied numbers (#10/#11).

## KEY FILES

| File | Purpose |
|------|---------|
| `scripts/next_c25_action.sh` | Session entry probe — prints the one ACTION to obey (cascade C25→C32-A) |
| `scripts/run_c25_durable.sh` (+ c26–c32) / `scripts/runner_alive.sh` / `scripts/bootstrap_env.sh` | Durable runners, duplicate guard, venv bootstrap |
| `scripts/verify_c25_focus_campaign.py` (+ c26–c32) | Authoritative acceptance gates (no-avoidance) |
| `scripts/session_gate.py` | 21-check done-gate; start + end of every session |
| `scripts/status_c25.sh` / `scripts/eta_c25.sh` / `scripts/check_c25_anchor.sh` | Cheap read-only diagnostics (nice'd) |
| `research_state/c27_retention_decision_20261212T203544Z.md` | Binding C27 BingX successor decision |

Environment: Python 3.10+ in `.venv` (bootstrap idempotent), data pre-cached
under `research_state/cache/`, no API keys required for C25.

---
**End of Handoff — 2026-12-16T08:29:30Z. Next session: run `bash scripts/next_c25_action.sh` first.**
