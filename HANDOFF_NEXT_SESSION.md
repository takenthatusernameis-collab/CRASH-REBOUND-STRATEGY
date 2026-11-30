# DURABLE HANDOFF — CRASH-REBOUND-STRATEGY
**Generated:** 2026-11-30T13:24:10Z
**Session Context:** Next agentic work session — heavy-work queue unblocking

---

## CURRENT CAMPAIGN CHAIN STATE

```
C25 (cost/funding fidelity)     → RUNNING (18/64 cells pending)
    ↓ blocked on C25 ACCEPTANCE: PASS
C26 (intrabar path + per-trade funding) → READY TO RUN (prereg done, 0/64 cells)
    ↓ blocked on C26 ACCEPTANCE: PASS
C27 (next-venue replication: KuCoin)     → READY TO RUN (prereg done, acquisition viable)
    ↓ blocked on C27 ACCEPTANCE: PASS
C28 (portfolio-level allocation)         → READY TO RUN (prereg done)
    ↓ blocked on C28 ACCEPTANCE: PASS
C29 (strict temporal OOS on archived window) → READY TO RUN (prereg done)
    ↓ blocked on C29 ACCEPTANCE: PASS
C30 (execution-realism stress)           → READY TO RUN (prereg done)
    ↓ blocked on C30 ACCEPTANCE: PASS
C31 (forward-time holdout: 2026-09-29 → 2026-11-21) → READY TO RUN (prereg done)
    ↓ blocked on C31 ACCEPTANCE: PASS
C32 (next-venue replication beyond C27)  → READY TO RUN (prereg done)
```

---

## IMMEDIATE BOTTLENECK: C25 COMPLETION

**Status:** `RUNNER: ALIVE` — 4 workers active on `run_c25_cost_fidelity_campaign.py --jobs 4 --resume`
**Pending cells (18/64):**
- `cost_taker_funding`: binance_um/2024,2025,2026YTD; mexc/2024,2025,2026YTD; bitget/2025,2026YTD
- `cost_stress`: binance_um/2025,2026YTD; mexc/2023,2024,2025,2026YTD; bitget/2023,2024,2025,2026YTD

**Gate output:** `C25 ACCEPTANCE: PENDING` — missing 18 cells + `cost_stress` verdict artifact

**Action required:** **DO NOT LAUNCH ANYTHING NEW.** Let the existing C25 runner complete. Monitor with:
```bash
bash scripts/status_c25.sh
```
When `C25 ACCEPTANCE: PASS` appears (or final verdict token), the C25 primary-arm `venue_totals` become the C26 fidelity anchor.

---

## NEXT ACTIONS SEQUENCE (MANDATORY ORDER)

### 1. Wait for C25 → ACCEPTANCE: PASS
- Current runner will finish the 18 pending cells (~2-4 hours at 4 workers)
- Verify gate shows `C25 ACCEPTANCE: PASS` (or terminal verdict token)
- Consolidated verdict will be written to `c25_decision_verdict_CONSOLIDATED_20261119T045500Z.json`

### 2. Launch C26 Durably
```bash
background_process start command="bash scripts/run_c26_durable.sh" persistent=true
```
- C26 prereg: `research_state/c26_prereg_20261119T121500Z.json` (sha-pinned, PRE_REGISTERED_BEFORE_COMPUTE)
- 64 cells (4 arms × 4 venues × 4 folds), full 20k/20k/2k draw floors
- Primary arm: `path_intrabar_combined` (per-trade funding + adverse-first intrabar)
- Anchor: must reproduce C25 `cost_taker_funding` per-venue/per-fold PnL within ±1.0

### 3. Sequential Chain Launch (each after predecessor ACCEPTANCE: PASS)
```bash
# After C26 PASS:
background_process start command="bash scripts/run_c27_durable.sh" persistent=true

# After C27 PASS:
background_process start command="bash scripts/run_c28_durable.sh" persistent=true

# After C28 PASS:
background_process start command="bash scripts/run_c29_durable.sh" persistent=true

# After C29 PASS:
background_process start command="bash scripts/run_c30_durable.sh" persistent=true

# After C30 PASS:
background_process start command="bash scripts/run_c31_durable.sh --direction c31-a" persistent=true

# After C31 PASS:
background_process start command="bash scripts/run_c32_durable.sh --direction c32-a" persistent=true
```

---

## GUARDRAILS — FUTURE AGENTS CANNOT AVOID

| Rule | Enforcement |
|------|-------------|
| **No C26 cell runs until C25 ACCEPTANCE: PASS** | `status_c26.sh` gate enforces; runner refuses |
| **No C27 cell runs until C26 ACCEPTANCE: PASS** | `status_c27.sh` gate enforces |
| **No C28–C32 cells run until predecessor PASS** | Each status script checks consolidated verdict |
| **Draw floors non-reducible** | 20k bootstrap / 20k permutation / 2k placebo / 2k strata — verified in `verify_cXX_focus_campaign.py` |
| **Signal path frozen** | RSI 21/20, target 9%, rebound short 9%/48b/40%, gross cap 120%, vol floor $5M, sizing 1.25%, ETH hedge on, seed 20261201 |
| **Liquidation distance fixed** | C24 primary d15: maint=14, buffer=1 → 15% |
| **Cost model frozen** | C25 primary (`cost_taker_funding`) |
| **Funding model honest** | OKX = UNAVAILABLE_FUNDING (never zero-filled) |
| **No same-data reruns** | Each campaign needs fresh prereg + anchor verification |
| **Artifacts immutable** | Never edit completed campaign outputs |

---

## VERIFICATION COMMANDS (RUN AFTER EACH LAUNCH)

```bash
# Check runner alive
bash scripts/status_c26.sh   # or c27, c28, c29, c30, c31, c32 with --direction

# Verify gate (run after all cells complete)
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py
# ... verify_c27, verify_c28, verify_c29, verify_c30, verify_c31, verify_c32
```

Each `verify_cXX_focus_campaign.py` emits `CX ACCEPTANCE: PASS` or terminal verdict token (`CX_REOPENS_C1_CX-1`, `CX_NO_GO_ROBUST_TO_...`, `CX_UNDERPOWERED`).

---

## RESEARCH QUESTION (UNCHANGED THROUGH CHAIN)

> **Does the pooled spec-literal crash-rebound edge survive sequential fidelity adjudication across margin/liquidation (C24), cost/funding (C25), intrabar path (C26), next-venue replication (C27), portfolio allocation (C28), temporal holdout (C29), execution realism (C30), forward-time holdout (C31), and further venue replication (C32)?**

Each campaign tests ONE additional fidelity axis. The NO_GO from C1-C23 is challenged at each step. Only if ALL campaigns return `REOPENS` does the edge survive.

---

## PROVENANCE CONSTANTS

- **Data:** Real exchange USDT-perp (OKX, Binance UM, MEXC, Bitget, KuCoin for C27+)
- **Cross-venue:** `true` (never Hyperliquid-native)
- **Synthetic/fabricated:** `false`
- **Archive manifests:** Required before any holdout/venue cell infers (C29, C31, C27+)
- **Immutable artifacts:** Once written, never modified

---

## IF SESSION ENDS / RUNNER DIES

1. **C25 runner is persistent** — survives session boundaries via `background_process persistent=true`
2. **Resume capability:** All campaigns use `--resume` with per-cell checkpoints (`cXX_ckpt_*.json`)
3. **Intra-cell draw checkpoints:** Every 500 permutation/placebo subsets (survives ~5 min max loss)
4. **To resume:** Re-run the same `background_process start` command — runner_alive check prevents duplicates

---

## ESCALATION: IF C25 STALLS

```bash
# Check runner processes
ps aux | grep run_c25_cost_fidelity_campaign

# Check logs
ls -la research_state/c25_run_*.log
tail -100 research_state/c25_run_*.log

# If truly dead (no processes, no progress for >30 min):
# 1. Verify venv: bash scripts/bootstrap_env.sh
# 2. Relaunch: background_process start command="bash scripts/run_c25_durable.sh" persistent=true
```

---

**THIS HANDOFF IS BINDING.** The heavy-work queue (C25→C32) must complete. No session may declare "no authorized work" while any campaign in the chain is PENDING. The next session **must** monitor C25 to completion, then launch C26, then C27, ..., through C32 sequentially. Each campaign is ~3-6 hours at 4 workers. Total remaining compute: ~24-48 hours wall time.