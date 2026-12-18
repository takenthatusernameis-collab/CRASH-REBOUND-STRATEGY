# CRASH-REBOUND-STRATEGY — Durable Handoff for Next Agentic Session
**Timestamp:** 2026-12-18T05:37:15Z
**Repository:** CRASH-REBOUND-STRATEGY (systematic quantitative trading strategy research)
**Campaign Chain:** C24 → C25 → C26 → C27 → C28 → C29 → C30 → C31 → C32 (strict sequential adjudication; no-avoidance rule enforced)

---

## CURRENT CAMPAIGN STATE (source of truth: `bash scripts/status_cXX.sh`)

| Campaign | Status | Blocker | Cells Done / Total | Runner |
|----------|--------|---------|-------------------|--------|
| **C25** | ✅ **PASS** | — | 64/64 | — |
| **C26** | 🔄 **IN PROGRESS** | — | 9/64 (path_base 9/16, 3 arms 0/16) | **ALIVE** (4 workers) |
| **C27** | ⏸️ BLOCKED | C26 incomplete + KuCoin acquisition | 0/12 | DEAD |
| **C28** (c28-a) | ⏸️ BLOCKED | C27 incomplete | 0/32 | DEAD |
| **C29** (c29-a) | ⏸️ BLOCKED | C28 incomplete | 0/32 | DEAD |
| **C30** (c30-a) | ⏸️ BLOCKED | C29 incomplete | 0/32 | DEAD |
| **C31** (c31-a) | ⏸️ BLOCKED | C30 incomplete + **4 holdout-window manifests missing** | 0/32 | DEAD |
| **C32** (c32-a) | ⏸️ BLOCKED | C31 incomplete | 0/32 | DEAD |

---

## CRITICAL BOTTLENECK: C26 IS THE ONLY ACTIVE CAMPAIGN
- **Runner:** 4 workers alive since ~2 hours ago (PID 3384 + 4 children)
- **Progress:** 9 of 64 cells complete (path_base on okx/binance_um 2023-2026YTD)
- **Remaining:** 55 cells (path_base mexc/bitget + all 3 fidelity arms × 4 venues × 4 folds)
- **Draw floors:** 20k bootstrap / 20k permutation / 2k placebo / 2k strata — **NON-NEGOTIABLE**
- **Signal path:** Frozen to C24/C25/C26/C31 sentinel (drift-checked in every cell)

**C26 must finish ALL 64 cells before C27 can launch.** No parallelization across campaigns permitted by the sequential adjudication chain.

---

## IMMEDIATE TASK FOR NEXT SESSION (NO AMBIGUITY, NO OPTIONALITY)

### 1. ENSURE C26 COMPLETION (PRIORITY 1 — BLOCKS EVERYTHING)
```bash
# Verify runner is still alive; if dead, restart IMMEDIATELY:
bash scripts/status_c26.sh
# If RUNNER: NOT ALIVE:
background_process start command="bash scripts/run_c26_durable.sh" persistent=true
```
- **Do not** reduce draw counts, substitute parameter searches, or skip cells.
- **Do not** declare "no authorized work" — C26 cells are explicit authorized work.
- Monitor `bash scripts/status_c26.sh` every 30 min until all 64 cells show `boot=20000 perm=20000 placebo=2000`.

### 2. PARALLEL PREPARATION (while C26 runs) — PREPARE C27 UNBLOCK
C27 requires **KuCoin acquisition provenance** before any cell can run. While C26 workers crunch:
```bash
# Verify KuCoin acquisition status:
cat research_state/c27_venue_acquisition_probe_20261119T215721Z.json
# If "first_continuous_bar" missing or "verified universe missing":
PYTHONPATH=. .venv/bin/python scripts/fetch_kucoin_perp_archive.py --source archive --input-archive <path>
PYTHONPATH=. .venv/bin/python scripts/derive_verified_universe.py --venue kucoin --require-complete-manifest
```
**No synthetic data permitted.** If archive unavailable, document the concrete blocker in the next handoff — do not zero-fill.

### 3. PARALLEL PREPARATION — PREPARE C31 HOLDOUT MANIFESTS
C31 `holdout_primary` arm (4 venues × 4 folds = 16 cells) **cannot infer until all 4 holdout-window manifests exist**:
```
research_state/cache/okx_1h_multiyear_20260929_20261121/
research_state/cache/binance_um_1h_multiyear_20260929_20261121/
research_state/cache/mexc_1h_multiyear_20260929_20261121/
research_state/cache/bitget_1h_multiyear_20260929_20261121/
```
While C26 runs, acquire these via:
```bash
# For each venue v in {okx, binance_um, mexc, bitget}:
PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py --venue v --start 2026-09-29 --end 2026-11-21
```
**No C31 cell may run until all 4 manifests are present.** This is a hard gate in `verify_c31_focus_campaign.py:116-125`.

---

## SEQUENTIAL UNBLOCK PLAN (MUST EXECUTE IN ORDER — NO SKIPPING)

| Step | Campaign | Trigger | Action | Verification |
|------|----------|---------|--------|--------------|
| 1 | **C26** | Runner alive | Wait for 64/64 cells | `bash scripts/status_c26.sh` → all cells show draws |
| 2 | **C26** | 64/64 cells | Auto-writes verdicts | `c26_decision_verdict_CONSOLIDATED_*.json` exists |
| 3 | **C27** | C26 PASS + KuCoin manifest | Launch durable runner | `bash scripts/status_c27.sh` → RUNNER: ALIVE |
| 4 | **C27** | 12/12 cells | Auto-writes verdicts | `c27_decision_verdict_CONSOLIDATED_*.json` exists |
| 5 | **C28** (c28-a) | C27 PASS | Launch durable runner | `bash scripts/status_c28.sh --direction c28-a` → RUNNER: ALIVE |
| 6 | **C28** | 32/32 cells | Auto-writes verdicts | `c28_decision_verdict_CONSOLIDATED_*.json` exists |
| 7 | **C29** (c29-a) | C28 PASS | Launch durable runner | `bash scripts/status_c29.sh --direction c29-a` → RUNNER: ALIVE |
| 8 | **C29** | 32/32 cells | Auto-writes verdicts | `c29_decision_verdict_CONSOLIDATED_*.json` exists |
| 9 | **C30** (c30-a) | C29 PASS | Launch durable runner | `bash scripts/status_c30.sh --direction c30-a` → RUNNER: ALIVE |
| 10 | **C30** | 32/32 cells | Auto-writes verdicts | `c30_decision_verdict_CONSOLIDATED_*.json` exists |
| 11 | **C31** (c31-a) | C30 PASS + **4 holdout manifests** | Launch durable runner | `bash scripts/status_c31.sh --direction c31-a` → RUNNER: ALIVE |
| 12 | **C31** | 32/32 cells | Auto-writes verdicts | `c31_decision_verdict_CONSOLIDATED_*.json` exists |
| 13 | **C32** (c32-a) | C31 PASS | Launch durable runner | `bash scripts/status_c32.sh --direction c32-a` → RUNNER: ALIVE |

**Each step is mandatory.** The acceptance gate scripts (`verify_cXX_focus_campaign.py`) enforce the chain — they will print `PENDING` with explicit reasons until the prior campaign's consolidated verdict exists.

---

## NO-AVOIDANCE RULES (ENFORCED BY THIS HANDOFF)

1. **No session may idle.** If C26 runner dies, restart it in the same session.
2. **No parameter searches.** Signal path is frozen (see `FROZEN_SIGNAL_PATH` in verify scripts).
3. **No reduced draws.** Floors are 20k/20k/2k/2k — hard-coded in `DRAW_FLOORS` / `DRAWS_FULL`.
4. **No synthetic data.** `fabricated_data: false` required in every artifact; provenance gates reject synthetic.
5. **No same-data reruns.** Each campaign is a distinct out-of-sample axis (venue, window, execution).
6. **No declaring "no authorized work".** The campaign chain *is* the authorized work until C32 PASS.
7. **No skipping campaigns.** Sequential adjudication is verified by gate scripts.

---

## CONCRETE FIRST COMMANDS FOR NEXT SESSION (COPY-PASTE READY)

```bash
# 1. Check C26 runner health (run immediately on session start)
bash scripts/status_c26.sh

# 2. If RUNNER: NOT ALIVE → restart with persistence
background_process start command="bash scripts/run_c26_durable.sh" persistent=true

# 3. While C26 runs, prepare KuCoin acquisition for C27 (parallel terminal)
cat research_state/c27_venue_acquisition_probe_20261119T215721Z.json
# If incomplete → fetch archive + derive verified universe

# 4. While C26 runs, prepare C31 holdout manifests (parallel terminal)
for v in okx binance_um mexc bitget; do
  PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py --venue $v --start 2026-09-29 --end 2026-11-21
done

# 5. Monitor C26 progress every 30 min until 64/64
watch -n 1800 'bash scripts/status_c26.sh | grep -E "(RUNNER|arm/venue|cells|gate)"'
```

---

## SUCCESS DEFINITION FOR THIS HANDOFF PERIOD

**Minimum viable progress:** C26 reaches 64/64 cells complete and writes `c26_decision_verdict_CONSOLIDATED_*.json`.

**Stretch progress:** C26 complete + C27 KuCoin acquisition done + C31 holdout manifests acquired → C27 and C31 ready to launch immediately on C26/C30 PASS respectively.

**Failure mode to avoid:** Session ends with C26 runner dead and no restart; C27 acquisition not attempted; C31 manifests not acquired. This handoff exists to prevent exactly that.

---

## CONTEXT PRESERVATION

- **Repository root:** `/home/runner/work/CRASH-REBOUND-STRATEGY/CRASH-REBOUND-STRATEGY`
- **Python env:** `.venv/bin/python` (PYTHONPATH=. required)
- **State directory:** `research_state/` (all prereg, checkpoints, verdicts, manifests)
- **Key configs:** `src/strategy/config.py` (StrategyConfig), `src/strategy/crash_rebound.py` (signal generation)
- **No external secrets needed** — all data is local/archive-based.

---

**This handoff is durable.** It remains valid until C32 ACCEPTANCE: PASS. Each subsequent session must read this file, execute the immediate task, and update the campaign state table above before writing the next handoff.