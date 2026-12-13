# NEXT AGENTIC SESSION — DURABLE HANDOFF
**Timestamp:** 2026-12-13T10:51:07Z
**Repository:** CRASH-REBOUND-STRATEGY
**Status:** CRITICAL PATH BLOCKED AT C25

---

## 🔴 CURRENT BOTTLENECK: C25 Cost-Fidelity Campaign (IN FLIGHT)

**Acceptance Gate:** `C25 ACCEPTANCE: PENDING`
**Missing Cells:** 15 cells in `cost_taker_funding` arm:
- `cost_taker_funding/binance_um/2025`, `cost_taker_funding/binance_um/2026YTD`
- `cost_taker_funding/mexc/2024`, `cost_taker_funding/mexc/2025`, `cost_taker_funding/mexc/2026YTD`
- `cost_taker_funding/bitget/2025` (plus 9 more)

**Active Processes:** 4 parallel workers running `scripts/run_c25_cost_fidelity_campaign.py --jobs 4 --resume` (PIDs 34851-34854, started 10:54Z)

**Log:** `research_state/c25_run_20261213T063139Z.log` — currently processing `cost_taker_funding binance_um 2025`

---

## ⛓️ DEPENDENCY CHAIN (MUST EXECUTE SEQUENTIALLY)

```
C25 (IN FLIGHT, 15 cells)
    ↓ must PASS
C26 Path-Fidelity (PENDING on C25)
    ↓ must PASS
C27 Venue-Retention (PENDING on C26)
    ↓ must PASS
C28 Alloc-Axis (FAIL — fidelity anchor mismatch vs C25 cost_taker_funding)
    ↓ must PASS
C29 Holdout-Base (PENDING on C28)
    ↓ must PASS
C30 Exec-Base (PENDING on C29)
    ↓ must PASS
C31 Holdout-Window (PENDING on C30 + holdout archive acquisition)
    ↓ must PASS
C32 Final-Consolidation (PENDING on C31)
```

**Rule:** Each campaign's acceptance gate (`verify_cXX_focus_campaign.py`) must print `PASS` before the next campaign's cells may run. `PENDING` means **not done** — the heavy battery must complete.

---

## 🎯 IMMEDIATE NEXT ACTIONS FOR NEXT SESSION

### 1. MONITOR C25 TO COMPLETION
```bash
# Watch the running campaign (4 jobs)
tail -f research_state/c25_run_20261213T063139Z.log

# Or poll acceptance gate
while true; do
  python3 scripts/verify_c25_focus_campaign.py 2>&1 | head -3
  sleep 30
done
```

### 2. ONCE C25 PASSES — EXECUTE CHAIN SEQUENTIALLY
For each campaign `XX` in `[26, 27, 28, 29, 30, 31, 32]`:

```bash
# A. Run the campaign (4 parallel jobs, resumable)
PYTHONPATH=. .venv/bin/python scripts/run_cXX_campaign.py --jobs 4 --resume
# (Use --direction cXX-a for C28/C29/C30/C31/C32; C26/C27 have no direction flag)

# B. Verify acceptance gate PASSES
python3 scripts/verify_cXX_focus_campaign.py [--direction cXX-a] 2>&1
# Must print: "CXX ACCEPTANCE: PASS"
# If PENDING → rerun campaign with --resume until PASS
# If FAIL → debug fidelity anchor / signal-path drift / missing cells
```

### 3. SPECIAL HANDLING FOR C28
- C28 has 3 directions: `c28-a`, `c28-b`, `c28-c` — **each must PASS**
- Fidelity anchor references **C25 cost_taker_funding venue_totals**:
  - `binance_um: -10087403.98`, `bitget: -8650142.45`, `mexc: -9548564.58`, `okx: 0`
- Current FAIL: `alloc_base` arm producing 0.0 PnL vs reference
- Fix: ensure C28 cells complete with correct frozen signal path

### 4. SPECIAL HANDLING FOR C31
- Requires **holdout-window archive manifests** for all 4 venues (okx, binance_um, mexc, bitget)
- No synthetic data allowed — must acquire real holdout data before cells can run
- Check `DATA_REQUEST_283D_HYPERLIQUID.md` and acquisition scripts

---

## 🛑 NO-AVOIDANCE RULES (ENFORCED BY ACCEPTANCE GATES)

1. **PENDING ≠ DONE** — The session MUST execute the heavy battery until gate prints PASS
2. **No skipping** — C28 cells cannot run until C27 PASS; C27 until C26; C26 until C25
3. **Fidelity anchor is mandatory** — Each campaign's fidelity arm must reproduce prior campaign's primary-arm venue_totals within ±1.0 USD
4. **Inference floors are mandatory** — 20k bootstrap, 20k permutation, 2k placebo, 2k strata per primary-arm cell
5. **No SMOKE artifacts** — Any `*_SMOKE.json` in research_state = FAIL
6. **Consolidated verdict required** — All arm verdicts + consolidated verdict with valid token

---

## 📋 VERIFICATION COMMANDS QUICK REFERENCE

```bash
# C25 (base)
python3 scripts/verify_c25_focus_campaign.py

# C26 (no direction)
python3 scripts/verify_c26_focus_campaign.py

# C27 (no direction)
python3 scripts/verify_c27_focus_campaign.py

# C28 (3 directions — each must PASS)
python3 scripts/verify_c28_focus_campaign.py --direction c28-a
python3 scripts/verify_c28_focus_campaign.py --direction c28-b
python3 scripts/verify_c28_focus_campaign.py --direction c28-c

# C29
python3 scripts/verify_c29_focus_campaign.py --direction c29-a

# C30
python3 scripts/verify_c30_focus_campaign.py --direction c30-a

# C31
python3 scripts/verify_c31_focus_campaign.py --direction c31-a

# C32
python3 scripts/verify_c32_focus_campaign.py --direction c32-a
```

---

## 💡 EXPECTED TIMELINE

- **C25 completion:** ~30-60 min (4 jobs, 15 cells remaining, each cell ~2-5 min)
- **C26-C27:** ~10-20 min each (fewer cells, path/venue fidelity)
- **C28:** ~30-45 min (3 directions × 4 venues × 4 folds = 192 cells)
- **C29-C30:** ~20-30 min each
- **C31:** ~30-60 min + archive acquisition time
- **C32:** ~20-30 min

**Total critical path:** ~3-5 hours of compute once C25 finishes.

---

## ⚡ IF SESSION INTERRUPTED

All campaigns support `--resume`. Checkpoints are in `research_state/cXX_ckpt_*.json`.
Re-run the same command with `--resume` to continue from last completed cell.

---

**END OF HANDOFF** — Next agent: start by checking C25 status, then execute the chain without deviation.