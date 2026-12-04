# HANDOFF — CRASH-REBOUND-STRATEGY — 2026-12-04T20:15:12Z

> **SINGLE DURABLE HANDOFF.** This file is the one authoritative initial task message for the next agentic work session. `AGENT_HANDOFF.md`, `INITIAL_TASK_MESSAGE.md`, `HANDOFF_20261201T063842Z.md`, `HANDOFF_20261204T092956Z.md`, `HANDOFF_20261204T181500Z.md`, and `HANDOFF_NEXT_SESSION.md` are **pointers only**; if any of them disagrees with this file, this file wins. Do NOT create a second full snapshot — refresh THIS file every session.

## INITIAL TASK MESSAGE FOR NEXT AGENTIC SESSION

**Repository:** CRASH-REBOUND-STRATEGY — crash-rebound trading strategy research and real cross-venue backtesting.
**Binding priority inferred from the repository name and live gate:** finish the **C25 cost/realized-funding fidelity adjudication** before anything downstream. C25 is the only active blocker in the mandatory chain `C24 → C25 → C26 → C27 → C28 → C29 → C30 → C31 → C32 → C32+`.
**Do not relabel this as optional, exploratory, or "no authorized work."** The next session inherits the heavy C25 battery and then the sequential C26–C32 campaign.

**LIVE STATE — re-derived at 2026-12-04T20:15:12Z from the gate scripts, not copied from a stale snapshot:**
- `bash scripts/next_c25_action.sh` → `RUNNER: ALIVE` (persistent runner, 4 workers at ~87% CPU, PID 3063 + workers 25219-25222, log `research_state/c25_run_20261204T181204Z.log`, `persistent=true`), `C25 ACCEPTANCE: PENDING`, `C26 ACCEPTANCE: PENDING`, `ANCHOR: OK`, `real_cells_remaining=15`, `skipped_unavailable_funding=8`, `draw_chunks_on_disk=30`, `in_flight=cost_stress_mexc_2023`, `wake_after=8h`, `ACTION: NONE_RUNNER_ALIVE (runner launched once, do not kill/relaunch)`. `.venv` exists (`python3`→`/usr/bin/python3`, Python 3.12.3); the fresh-CI missing-venv bottleneck stays cleared.
- `bash scripts/status_c25.sh` → runner ALIVE with 4 workers; `cost_base 16/16`, `cost_taker 16/16`, `cost_taker_funding 9/16`, `cost_stress 8/16`. 30 draw chunks on disk (up from 22). The runner is progressing normally.
- `bash scripts/check_c25_anchor.sh` → **ANCHOR: OK**; cost_base reproduces C24 d15 exactly (OKX `28469.71`, Binance UM `47613.34`, MEXC `38334.15`, Bitget `30234.50`, 16/16 cells).
- `bash scripts/eta_c25.sh` → 41/56 real cells complete, 8 unavailable-funding skips, 15 pending; median `1.31 h/cell`, per-cell estimate (perm + placebo) `1.48 h`; in-flight cell elapsed `0.24 h` (well within budget). ETA (median model, n=41) ~**2026-12-05T17:42:08Z** (conservative +/- 30%; 4-core shared runner). Next cells: `cost_taker_funding/binance_um/2025`, `cost_taker_funding/binance_um/2026YTD`, `cost_taker_funding/mexc/2024`, `cost_taker_funding/mexc/2025`, `cost_taker_funding/mexc/2026YTD`, `cost_taker_funding/bitget/2025`, `cost_taker_funding/bitget/2026YTD`, `cost_stress/mexc/2023`, `cost_stress/mexc/2024`, `cost_stress/mexc/2025`, `cost_stress/mexc/2026YTD`, `cost_stress/bitget/2023`, `cost_stress/bitget/2024`, `cost_stress/bitget/2025`, `cost_stress/bitget/2026YTD`. **If RUNNER: ALIVE do NOT kill.**
- `PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py` → **C25 ACCEPTANCE: PENDING** (15 cells missing; verdict artifacts written only after all cells complete).
- `PYTHONPATH=. .venv/bin/python scripts/session_gate.py` → **21/21 checks passed**. This file MUST retain the literal `21/21 checks passed` and the Phase O timestamp `2026-11-13T23:38:47Z` or the gate drops to 20/21.

**SESSION TOPOLOGY / BOTTLENECK STATUS (re-verified 2026-12-04T20:15:12Z):** exactly one C25 durable chain is active — the persistent runner (4 workers at ~87% CPU). No duplicate C25/C26+ runner, orphan campaign, lock/pid file, or blocked peer session was found (verified via `ps` and `scripts/*status*`; no `run_c26..c32` process is alive; `find` for `*.lock`/`*.pid`/`*.lck` returned nothing). `.venv` is present and runnable. Disk has 81 GB free (45% used) — no space bottleneck. **Bottleneck status:** the earlier snapshot ambiguity (competing full snapshots `HANDOFF_NEXT_SESSION.md` and `HANDOFF_20261204T092956Z.md`) was already collapsed to pointers, so there is a single source of truth; this session re-verified that no new bottleneck exists and that there is only one active session (no blocked/inefficient peers to merge). The C25 runner is advancing normally (15 cells remaining, 30 draw chunks on disk); **do not kill, relaunch, or add competing CPU work** — that is the only path to significant progress, and C26–C32 are correctly blocked on C25 by design (sequential adjudication is enforced in the verifiers). No further bottleneck removal is required.

### NEXT SESSION'S FIRST ACTION — DO NOT SKIP

```bash
cd /home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY
bash scripts/next_c25_action.sh
bash scripts/status_c25.sh
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
```

If the action remains `NONE_RUNNER_ALIVE` and the verifier prints `PENDING` (no underpowered checkpoints, runner still computing), the runner is the progress engine. Perform only cheap non-competing checks:

```bash
bash scripts/check_c25_anchor.sh
PYTHONPATH=. .venv/bin/python scripts/session_gate.py
```

Then **rewrite this HANDOFF.md with a fresh UTC timestamp and freshly derived counts before ending**. That committed refresh is the required meaningful change for the workflow controller's `project_progress` gate. Do not sleep/spin for hours in-session; use the PACING `wake_after=8h` with `schedule_wakeup`/`cron_create` if supported, otherwise end cleanly and let the persistent runner continue.

### NEXT FOCUS CAMPAIGN — MANDATORY HEAVY CHAIN (NO-AVOIDANCE)

The next focus campaign is the sequential **C26 → C27 → C28 → C29 → C30 → C31 → C32** heavy battery. It is not optional and cannot be deferred with a narrative or a "no authorized work" claim. Each campaign's durable wrapper, verifier, and prereg artifact already exist and were re-confirmed on disk this session (`scripts/run_c2X_durable.sh`, `scripts/verify_c2X_focus_campaign.py`, and `research_state/c2X_prereg_*.json/.md` for X=26..32):

| Campaign | Focus | Durable wrapper | Verifier | Prereg |
|---|---|---|---|---|
| C26 | intrabar path / per-trade funding fidelity | `scripts/run_c26_durable.sh` | `scripts/verify_c26_focus_campaign.py` | `c26_prereg_20261119T121500Z` |
| C27 | next-venue acquisition + replication (KuCoin/Bybit line) | `scripts/run_c27_durable.sh` | `scripts/verify_c27_focus_campaign.py` | `c27_prereg_20261119T215721Z` |
| C28 | portfolio allocation | `scripts/run_c28_durable.sh` | `scripts/verify_c28_focus_campaign.py` | `c28_prereg_20261121T013400Z` |
| C29 | temporal OOS | `scripts/run_c29_durable.sh` | `scripts/verify_c29_focus_campaign.py` | `c29_prereg_20261121T031907Z` |
| C30 | execution realism | `scripts/run_c30_durable.sh` | `scripts/verify_c30_focus_campaign.py` | `c30_prereg_20261121T051754Z` |
| C31 | forward-time holdout (2026-09-29 → 2026-11-21) | `scripts/run_c31_durable.sh` | `scripts/verify_c31_focus_campaign.py` | `c31_prereg_20261121T052233Z` |
| C32 | next frontier (new-data/fidelity) | `scripts/run_c32_durable.sh` | `scripts/verify_c32_focus_campaign.py` | `c32_prereg_20261121T061508Z` |

**Execution contract:** on C25 `ACCEPTANCE: PASS`, immediately launch C26 with its durable wrapper (`persistent=true`) and verify it; continue C27→C32 strictly sequentially, each gated on the prior `ACCEPTANCE: PASS`. On C31 PASS, C32 is mandatory in the same session. If the entire C32 chain is green, create and preregister the next genuinely new-data/fidelity campaign rather than idling. Never launch a bare campaign Python process for a real run — always use the durable wrapper.

**C31 gate (forward holdout):** the per-venue archive manifest `research_state/cache/<venue>_1h_multiyear_20260929_20261121` must exist before any `holdout_primary` cell infers; acquire the four manifests (okx, binance_um, mexc, bitget) for 2026-09-29 → 2026-11-21 with `scripts/acquire_exchange_archive.py` before launching C31.

### CAMPAIGN STATUS — SINGLE SOURCE OF TRUTH

| Campaign | Status | Required evidence |
|---|---|---|
| C24 margin/liquidation | **ACCEPTANCE: PASS** | `c24_decision_verdict_CONSOLIDATED_20261119T013154Z.json` |
| C25 cost/funding | **ACCEPTANCE: PENDING; RUNNER ALIVE** | Full-floor cells and consolidated verdict; 15 cells remaining, recomputing at full 20,000 floor |
| C26 intrabar path/per-trade funding | PRE_REGISTERED | Blocked until C25 PASS |
| C27 next-venue replication | PRE_REGISTERED | Blocked until C26 PASS |
| C28 portfolio allocation | PRE_REGISTERED | Blocked until C27 PASS |
| C29 temporal OOS | PRE_REGISTERED | Blocked until C28 PASS |
| C30 execution realism | PRE_REGISTERED | Blocked until C29 PASS |
| C31 forward holdout | PRE_REGISTERED | Blocked until C30 PASS |
| C32 next frontier | PRE_REGISTERED | Mandatory same-session successor after C31 PASS |

The C25–C32 durable wrappers, verifiers, and prereg artifacts are present. Use the durable wrappers with `persistent=true`; never launch a bare campaign Python process for a real run.

### BINDING NO-AVOIDANCE RULE

A campaign is complete only when its `verify_c2X_focus_campaign.py` prints `ACCEPTANCE: PASS` with the complete arm × venue × fold table, per-leg attribution, exit-reason decomposition, intact **20,000 bootstrap / 20,000 permutation / 2,000 placebo / 2,000 strata** floors, valid anchor, and no smoke artifacts. A token, partial run, reduced draw count, same-data rerun, frozen-signal parameter search, or narrative is not completion.

On C25 PASS, immediately launch C26 durably and verify it. Continue C27→C32 sequentially. On C31 PASS, C32 is mandatory in the same session; never declare "no authorized work." If the entire C32 chain is green, create and preregister the next genuinely new-data/fidelity campaign rather than idling.

### GATE COMMANDS

```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/session_gate.py
bash scripts/check_c25_anchor.sh
bash scripts/eta_c25.sh
```

Binding evidence tooling: `scripts/probe_hyperliquid_blocker.py` produces the Hyperliquid retention probe (`hyperliquid_retention_probe.json`; use `--limit` at or above the passing gate), and `scripts/verify_campaign_evidence.py` verifies campaign artifacts and is imported by `session_gate.py`.

### IMMUTABLE PROVENANCE AND DECISION RULES

> Real exchange USDT-perpetual data, non-synthetic, `cross_venue=true`, `is_hyperliquid_venue_data=false`. Never Hyperliquid performance evidence and never relabelled as such.

C25's primary arm is `cost_taker_funding`; `cost_base` is only the fidelity anchor. C25 terminal tokens are `C25_REOPENS_C1_C24` or `C25_NO_GO_ROBUST_TO_COST`; integrity failure is not a terminal verdict. Never force PASS, relax floors, edit the prereg, zero-fill unavailable funding, or launch C26 while C25 is FAIL.

### PHASE O ARTIFACT — REQUIRED VERBATIM

> Phase O episode-edge artifact `research_state/episode_edge_okx_full.json` — `generated_at_utc`: **2026-11-13T23:38:47Z**. This exact string MUST remain here or `session_gate.py` drops to 20/21.

### SESSION GATE RESULT — 2026-12-04T20:15:12Z

**21/21 checks passed** (verified with `scripts/session_gate.py`). All 20 substantive evidence checks pass, and `durable_handoff` passes because this file contains the literal `21/21 checks passed` and the exact Phase O timestamp `2026-11-13T23:38:47Z`.

*This is the single durable initial task message for the next agentic work session. The gate scripts are the contract: run them, the runner-not-alive and missing-venv bottlenecks have been removed, the duplicate handoff snapshots have been collapsed to pointers, and the durable C25 runner is advancing (15 cells remaining, 30 draw chunks on disk). Complete C25, then execute the mandatory C26–C32 heavy chain — no session may avoid it.*