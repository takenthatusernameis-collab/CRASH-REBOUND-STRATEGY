# DURABLE HANDOFF — NEXT AGENTIC WORK SESSION
**Timestamp:** 2026-11-29T18:09:13Z
**Repository:** CRASH-REBOUND-STRATEGY
**Session Goal:** Unblock the C25→C32 heavy queue and drive C32 to ACCEPTANCE: PASS

---

## CURRENT STATE (as of 2026-11-29T18:10Z)

| Campaign | Status | Blocker | Cells Done/Total |
|----------|--------|---------|------------------|
| **C24** | ✅ PASS (`C24_REOPENS_C1_C23`) | — | 80/80 |
| **C25** | 🔄 **IN FLIGHT** (bgp_2278f3c53001v2J5KN8juY46x1) | — | 49/64 (15 pending) |
| **C26** | ⏳ PENDING | C25 ACCEPTANCE: PASS | 0/64 |
| **C27** | ⏳ PENDING | C26 ACCEPTANCE: PASS | 0/12 |
| **C28** | ❌ FAIL (anchor mismatch — expected, no cells run) | C27 ACCEPTANCE: PASS | 0/32 |
| **C29** | ⏳ PENDING | C28 ACCEPTANCE: PASS | 0/32 |
| **C30** | ⏳ PENDING | C29 ACCEPTANCE: PASS | 0/32 |
| **C31** | ⏳ PENDING | C30 PASS + holdout-window manifests | 0/32 |
| **C32** | ⏳ PENDING (prereg built for `c32-a`) | C31 ACCEPTANCE: PASS | 0/32 |

**Root bottleneck:** C25 completion (15 cells: `cost_taker_funding` mexc/bitget 2024-2026YTD, `cost_stress` binance_um/mexc/bitget 2025-2026YTD).

**Background process:** `bgp_2278f3c53001v2J5KN8juY46x1` running `bash scripts/run_c25_durable.sh` (persistent, survives session boundaries).

---

## IMMEDIATE NEXT ACTIONS (execute in order)

### 1. Monitor C25 to completion
```bash
# Check live status (run repeatedly)
bash scripts/status_c25.sh --direction c25-a

# Or tail the durable log
tail -f research_state/c25_run_20261129T134708Z.log
```
**Wait for:** `C25 ACCEPTANCE: PASS` (all 64 cells done, consolidated verdict written).

---

### 2. Launch C26 (Intrabar-Path Fidelity)
```bash
# C26 is blocked on C25 PASS — launch once C25 passes
background_process start \
  command="bash scripts/run_c26_durable.sh" \
  persistent=true \
  description="C26 path fidelity campaign"
```
**Verify:** `bash scripts/status_c26.sh --direction c26-a` → `C26 ACCEPTANCE: PASS`

---

### 3. Launch C27 (Next-Venue Replication: KuCoin)
```bash
# C27 blocked on C26 PASS — KuCoin multiyear archive already acquired (ACQUISITION_VIABLE)
background_process start \
  command="bash scripts/run_c27_durable.sh" \
  persistent=true \
  description="C27 KuCoin replication campaign"
```
**Verify:** `bash scripts/status_c27.sh --direction c27-a` → `C27 ACCEPTANCE: PASS`

---

### 4. Launch C28-A (Portfolio-Level Allocation & Correlation)
```bash
# C28-A prereg exists (c28-a). Blocked on C27 PASS.
# Fidelity anchor: alloc_base must reproduce C25/C26 primary within ±1.0
background_process start \
  command="bash scripts/run_c28_durable.sh --direction c28-a" \
  persistent=true \
  description="C28-A portfolio allocation campaign"
```
**Verify:** `bash scripts/status_c28.sh --direction c28-a` → `C28 ACCEPTANCE: PASS`

---

### 5. Launch C29-A (Strict Temporal OOS Holdout)
```bash
# C29-A prereg exists. Blocked on C28 PASS.
background_process start \
  command="bash scripts/run_c29_durable.sh --direction c29-a" \
  persistent=true \
  description="C29-A temporal holdout campaign"
```
**Verify:** `bash scripts/status_c29.sh --direction c29-a` → `C29 ACCEPTANCE: PASS`

---

### 6. Launch C30-A (Execution-Realism Stress)
```bash
# C30-A prereg exists. Blocked on C29 PASS.
background_process start \
  command="bash scripts/run_c30_durable.sh --direction c30-a" \
  persistent=true \
  description="C30-A execution realism campaign"
```
**Verify:** `bash scripts/status_c30.sh --direction c30-a` → `C30 ACCEPTANCE: PASS`

---

### 7. Acquire C31 Holdout-Window Manifests (2026-09-29 → 2026-11-21)
**CRITICAL:** C31 `holdout_primary` cells CANNOT run until real archive manifests exist for all 4 venues.
```bash
# Acquire missing manifests (run for each venue)
PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py \
  --venue okx --start 2026-09-29 --end 2026-11-21 --timeframe 1h
PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py \
  --venue binance_um --start 2026-09-29 --end 2026-11-21 --timeframe 1h
PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py \
  --venue mexc --start 2026-09-29 --end 2026-11-21 --timeframe 1h
PYTHONPATH=. .venv/bin/python scripts/acquire_exchange_archive.py \
  --venue bitget --start 2026-09-29 --end 2026-11-21 --timeframe 1h
```
**Verify:** `bash scripts/status_c31.sh --direction c31-a` → all 4 venues show "manifest present".

---

### 8. Launch C31-A (Forward-Time Holdout)
```bash
# C31-A prereg exists. Blocked on C30 PASS + manifests acquired.
background_process start \
  command="bash scripts/run_c31_durable.sh --direction c31-a" \
  persistent=true \
  description="C31-A forward-time holdout campaign"
```
**Verify:** `bash scripts/status_c31.sh --direction c31-a` → `C31 ACCEPTANCE: PASS`

---

### 9. Launch C32-A (Next-Venue Replication Beyond C27)
```bash
# C32-A prereg already built (c32_prereg_20261121T061508Z.json).
# Direction c32-a = next_venue_replication on a venue no C1-C31 cell has scored.
# Fidelity anchor: venue_base must reproduce C31 primary-arm within ±1.0.
background_process start \
  command="bash scripts/run_c32_durable.sh --direction c32-a" \
  persistent=true \
  description="C32-A next-venue replication campaign"
```
**Verify:** `bash scripts/status_c32.sh --direction c32-a` → `C32 ACCEPTANCE: PASS`

---

## NO-AVOIDANCE RULES (MANDATORY)

1. **No campaign may be skipped.** The chain is sequential: C25→C26→C27→C28→C29→C30→C31→C32.
2. **No reduced draws.** All campaigns use 20k bootstrap / 20k permutation / 2k placebo / 2k strata floors.
3. **No same-data reruns.** Each campaign requires fresh prereg + anchor verification.
4. **No "no authorized work".** C32 exists explicitly so the queue never terminates.
5. **Fidelity anchors are mandatory.** Each campaign's fidelity_arm must reproduce the prior primary-arm PnL within ±1.0 before inference runs.
6. **C31 requires real holdout-window manifests.** No synthetic data, no gap-fill.
7. **C32 requires a NEW independent venue.** Not re-scoring archived data.

---

## KEY FILES & ARTIFACTS

| File | Purpose |
|------|---------|
| `research_state/c25_run_*.log` | C25 durable run log (tail for progress) |
| `scripts/status_c{25..32}.sh` | Read-only status probes (never launch/kill) |
| `scripts/run_c{25..32}_durable.sh` | Persistent launch wrappers (use with `background_process start persistent=true`) |
| `scripts/verify_c{25..32}_focus_campaign.py` | Acceptance gates (PASS/PENDING/FAIL) |
| `research_state/c32_prereg_20261121T061508Z.json` | C32-A prereg (already built, sha-pinned) |
| `research_state/c31_prereg_20261121T052233Z.json` | C31-A prereg |
| `research_state/c30_prereg_20261121T051754Z.json` | C30-A prereg |
| `research_state/c29_prereg_20261121T031907Z.json` | C29-A prereg |
| `research_state/c28_prereg_20261121T013400Z.json` | C28-A prereg (direction c28-a selected) |
| `research_state/c27_prereg_20261119T215721Z.json` | C27 prereg (KuCoin) |
| `research_state/c26_prereg_20261119T121500Z.json` | C26 prereg |
| `research_state/c25_prereg_20261119T045500Z.json` | C25 prereg |

---

## IF C25 BACKGROUND PROCESS DIES

```bash
# Restart C25 (resumes from checkpoints)
background_process start \
  command="bash scripts/run_c25_durable.sh" \
  persistent=true \
  description="C25 cost fidelity campaign (restart)"
```

The runner uses `--resume` and `C25_DRAW_RESUME=1` (checkpoint every 500 draws) — max ~5 min work loss.

---

## SUCCESS CRITERIA FOR THIS HANDOFF

The next session succeeds when **C32 ACCEPTANCE: PASS** is printed by `verify_c32_focus_campaign.py --direction c32-a`, with:
- Consolidated verdict = `SUPERSEDED_BY_C32` (edge re-opened) OR `C1-C32 NO_GO ROBUST TO MARGIN, COST, PATH, ALLOCATION, HOLDOUT, EXECUTION REALISM, FORWARD-TIME HOLDOUT AND VENUE REPLICATION`
- All 32 C32 cells (2 arms × 4 venues × 4 folds) complete with full inference floors
- Fidelity anchor `VENUE_ANCHOR_REPRODUCED` achieved
- No drift, no smoke artifacts, no draw-floor violations

---

**Do not declare completion until C32 ACCEPTANCE: PASS.** The heavy queue must not terminate.