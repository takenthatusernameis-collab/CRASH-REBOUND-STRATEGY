# CRASH-REBOUND-STRATEGY — NEXT AGENTIC SESSION HANDOFF
**Timestamp:** 2026-12-17T10:31:15Z
**Repository:** CRASH-REBOUND-STRATEGY
**Session Context:** Pipeline unblocking — C26 is the sole active bottleneck

---

## 🎯 EXECUTIVE SUMMARY

**C26 (Path Fidelity) is the only campaign with a LIVE RUNNER.** It has completed **1 of 64 cells** (path_base/okx/2023). Everything downstream (C27→C28→C29→C30→C31→C32) is hard-blocked on C26 ACCEPTANCE: PASS.

**Your mandate:** Ensure C26 completes → cascade the chain → reach C32 ACCEPTANCE: PASS.

---

## 📊 PIPELINE STATUS (CRITICAL PATH)

| Campaign | Status | Blocker | Cells Done/Total | Runner |
|----------|--------|---------|------------------|--------|
| **C24** | ✅ **PASS** | — | 80/80 | — |
| **C25** | ✅ **PASS** | — | 64/64 | — |
| **C26** | 🔄 **IN FLIGHT** | — | **1/64** | ✅ ALIVE (4 workers) |
| **C27** | ⛔ BLOCKED | C26 PASS + BingX acquisition | 0/12 | — |
| **C28** | ⛔ BLOCKED | C27 PASS | 0/32 | — |
| **C29** | ⛔ BLOCKED | C28 PASS | 0/32 | — |
| **C30** | ⛔ BLOCKED | C29 PASS | 0/32 | — |
| **C31** | ⛔ BLOCKED | C30 PASS + 4 venue manifests | 0/32 | — |
| **C32** | ⛔ BLOCKED | C31 PASS | 0/32 | — |

---

## 🚨 IMMEDIATE ACTIONS (DO NOT DEVIATE)

### 1. MONITOR C26 TO COMPLETION
```bash
# Watch live progress (runner already alive with 4 workers)
bash scripts/status_c26.sh --direction c26-a
```
- **Expected runtime:** Hours (63 cells remaining × ~20k bootstrap each)
- **Do NOT kill/restart** — it resumes via `--resume` flag
- **Check every 30-60 min** until `C26 ACCEPTANCE: PASS` appears

### 2. PRE-STAGE C27 BINGX ACQUISITION (PARALLEL, NON-BLOCKING)
While C26 runs, **acquire BingX data** — C27 cannot start without it:
```bash
# Required before any C27 cell can infer
PYTHONPATH=. .venv/bin/python scripts/fetch_bingx_perp_archive.py
PYTHONPATH=. .venv/bin/python scripts/derive_verified_universe.py --require-complete-manifest
```
- Gate check: `research_state/c27_venue_acquisition_probe_*.json` shows `BingX acquisition provenance missing first_continuous_bar`
- This is a **hard prerequisite** — do it now while C26 computes

### 3. PRE-STAGE C31 HOLDOUT MANIFESTS (PARALLEL, NON-BLOCKING)
C31 needs 2026-09-29 → 2026-11-21 archives for **all 4 venues**:
```bash
# For each venue: okx, binance_um, mexc, bitget
PYTHONPATH=. .venv/bin/python scripts/fetch_hyperliquid_candles.py  # adapt per venue
# Or use venue-specific fetch scripts (e.g., fetch_bitget_perp_archive.py)
```
- Status shows: `manifest MISSING (no C31 holdout_primary cell may infer until acquired)`
- **No synthetic data allowed** — real archives required

---

## 🔗 CASCADE SEQUENCE (AUTO-TRIGGER ON EACH PASS)

Once C26 PASS → **immediately launch C27**:
```bash
background_process start command="bash scripts/run_c27_durable.sh" persistent=true
```

Once C27 PASS → **immediately launch C28**:
```bash
background_process start command="bash scripts/run_c28_durable.sh --direction c28-a" persistent=true
```

Once C28 PASS → **immediately launch C29**:
```bash
background_process start command="bash scripts/run_c29_durable.sh --direction c29-a" persistent=true
```

Once C29 PASS → **immediately launch C30**:
```bash
background_process start command="bash scripts/run_c30_durable.sh --direction c30-a" persistent=true
```

Once C30 PASS → **immediately launch C31** (if manifests ready):
```bash
background_process start command="bash scripts/run_c31_durable.sh --direction c31-a" persistent=true
```

Once C31 PASS → **immediately launch C32**:
```bash
background_process start command="bash scripts/run_c32_durable.sh --direction c32-a" persistent=true
```

---

## ✅ VERIFICATION GATES (NON-NEGOTIABLE)

After each campaign completes, **run its verify script** before declaring PASS:
```bash
PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py --direction c26-a
PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py
PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py --direction c28-a
PYTHONPATH=. .venv/bin/python scripts/verify_c29_focus_campaign.py --direction c29-a
PYTHONPATH=. .venv/bin/python scripts/verify_c30_focus_campaign.py --direction c30-a
PYTHONPATH=. .venv/bin/python scripts/verify_c31_focus_campaign.py --direction c31-a
PYTHONPATH=. .venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a
```
- Each verify outputs `C<NN> ACCEPTANCE: PASS` or `PENDING` with specific reasons
- **Only PASS unblocks the next campaign**

---

## 🛡️ ANTI-PATTERNS (FORBIDDEN)

| ❌ Forbidden | ✅ Required |
|--------------|-------------|
| Kill C26 runner "to restart clean" | Let `--resume` handle continuation |
| Skip BingX acquisition for C27 | Complete `fetch_bingx_perp_archive.py` + `derive_verified_universe.py` first |
| Skip C31 holdout manifests | Acquire all 4 venue archives for 2026-09-29→2026-11-21 |
| Launch C27 before C26 PASS | Gate enforces: `no C27 cell may run until C26 completes` |
| Declare PASS without verify script | Run `verify_c<NN>_focus_campaign.py` every time |
| Work on C28-C32 before predecessors | Strict dependency chain: C26→C27→C28→C29→C30→C31→C32 |

---

## 📋 SESSION END CHECKLIST

Before ending your session, confirm:
- [ ] C26 runner still alive (or completed with PASS)
- [ ] BingX acquisition complete for C27 (probe shows `ACQUISITION_VIABLE`)
- [ ] C31 holdout manifests acquired for all 4 venues
- [ ] Next campaign in chain launched immediately upon predecessor PASS
- [ ] Verify script run and PASS confirmed for each completed campaign
- [ ] Updated status captured: `bash scripts/status_c<NN>.sh --direction c<NN>-a`

---

## 🎯 SUCCESS DEFINITION

**This session succeeds when:** C32 shows `C32 ACCEPTANCE: PASS` with consolidated verdict present.

**Minimum viable progress:** C26 reaches PASS + C27 launched + BingX acquired + C31 manifests acquired.

---

## 📁 KEY FILES TO MONITOR

```
research_state/c26_decision_verdict_CONSOLIDATED_20261119T121500Z.json  # C26 PASS signal
research_state/c27_venue_acquisition_probe_20261119T215721Z.json       # BingX ready signal
research_state/cache/{okx,binance_um,mexc,bitget}_1h_multiyear_20260929_20261121/  # C31 manifests
research_state/c32_decision_verdict_CONSOLIDATED_20261121T061508Z.json  # FINAL TARGET
```

---

**END OF HANDOFF — NEXT AGENT: EXECUTE THE ABOVE WITHOUT DEVIATION**