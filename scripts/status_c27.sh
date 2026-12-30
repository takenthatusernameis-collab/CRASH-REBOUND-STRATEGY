#!/usr/bin/env bash
# One-shot, read-only C27 status probe. Never launches, never kills, never blocks.
# Usage: bash scripts/status_c27.sh
#
# Reports the CURRENT BingX successor prereg (TS 20261217T034500Z). The original
# KuCoin prereg (TS 20261119T215721Z) is CLOSED OUT as
# C27_FUTURES_RETENTION_BLOCKED_NO_2023_PERP and is not a launch target.
set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
PY="$REPO/.venv/bin/python"
TS="20261217T034500Z"

echo "UTC: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "C27 campaign: next independent USDT-perp venue replication (venue: bingx successor) (ts=$TS)"

echo "--- prereg ---"
PREREG="research_state/c27_prereg_${TS}.json"
if [ -f "$PREREG" ]; then
  echo "  present: $PREREG"
  "$PY" -c "import json,sys; p=json.load(open('$PREREG')); print('  status:', p.get('prereg_status')); print('  campaign:', p.get('campaign')); print('  title:', p.get('title'))" 2>/dev/null || echo "  (unreadable)"
else
  echo "  missing: $PREREG  -> restore the preregistered BingX successor prereg before compute"
fi

echo "--- acquisition gate (BingX cache + verified universe + recorded taker bps) ---"
BINGX_CACHE="$(ls -d research_state/cache/bingx_1h_* 2>/dev/null | head -1)"
if [ -n "${BINGX_CACHE:-}" ] && [ -f "${BINGX_CACHE}/provenance.json" ]; then
  echo "  present: ${BINGX_CACHE}/provenance.json"
  "$PY" -c "import json; p=json.load(open('${BINGX_CACHE}/provenance.json')); print('  first_continuous_bar:', p.get('first_continuous_bar')); print('  taker_bps:', p.get('taker_bps'))" 2>/dev/null || echo "  (unreadable)"
else
  echo "  missing: BingX cache provenance -> run: PYTHONPATH=. .venv/bin/python scripts/fetch_bingx_perp_archive.py (modeled on fetch_mexc_perp_archive.py)"
fi
if [ -f research_state/universe_bingx_verified.json ]; then
  echo "  present: research_state/universe_bingx_verified.json"
  "$PY" -c "import json; u=json.load(open('research_state/universe_bingx_verified.json')); print('  selected_count:', u.get('selected_count'), 'real_market_data:', u.get('real_market_data'))" 2>/dev/null || true
else
  echo "  missing: research_state/universe_bingx_verified.json -> run: .venv/bin/python scripts/derive_verified_universe.py --manifest research_state/cache/bingx_1h_20240427_20260928/provenance.json --cache-dir research_state/cache/bingx_1h_20240427_20260928 --output research_state/universe_bingx_verified.json --require-complete-manifest --universe-file research_state/bingx_complete_scope_20261223T1436Z.json"
fi

echo "--- gate dependency (C26 must PASS before any C27 cell) ---"
C26_CONSOLIDATED="research_state/c26_decision_verdict_CONSOLIDATED_20261119T121500Z.json"
if [ -f "$C26_CONSOLIDATED" ]; then
  echo "  present: $C26_CONSOLIDATED (artifact existence alone is NOT PASS: the CONSOLIDATED can be stale from a prior partial run)"
else
  echo "  missing: $C26_CONSOLIDATED"
fi
if [ -x "$PY" ] && [ -f scripts/verify_c26_focus_campaign.py ]; then
  C26_OUT="$(PYTHONPATH=. "$PY" scripts/verify_c26_focus_campaign.py 2>&1)"
  C26_RC=$?
  echo "$C26_OUT" | grep -E '^C26 ACCEPTANCE:|^  (FAIL|PENDING):' | head -20 || true
  if [ "$C26_RC" -eq 0 ] && echo "$C26_OUT" | grep -q '^C26 ACCEPTANCE: PASS'; then
    echo "  AUTHORITATIVE GATE: C26 ACCEPTANCE: PASS — C27 cells may run"
  else
    echo "  AUTHORITATIVE GATE: C26 is NOT PASS (FAIL/PENDING) — no C27 cell may run yet; do not treat the stale CONSOLIDATED above as PASS"
  fi
else
  echo "  missing venv ($PY) or verify_c26_focus_campaign.py; run: bash scripts/bootstrap_env.sh"
fi

echo "--- runner ---"
. "$REPO/scripts/runner_alive.sh"
if runner_alive "run_c27_campaign.py --jobs"; then
  echo "RUNNER: ALIVE"
  runner_ps "run_c27_campaign.py --jobs"
else
  echo "RUNNER: NOT ALIVE -> launch once with: background_process start command=\"bash scripts/run_c27_durable.sh\" persistent=true"
fi

echo "--- arm/venue/fold cells (a cell is DONE only when its ckpt exists) ---"
ARMS=$("$PY" -c "import json; p=json.load(open('research_state/c27_prereg_${TS}.json')); print(','.join(p.get('arms', {}).keys()))" 2>/dev/null || echo "path_base,cost_taker_funding,path_intrabar_combined")
if [ -z "$ARMS" ]; then
  echo "  (cannot enumerate arms; prereg missing or unreadable)"
else
  for arm in $(echo "$ARMS" | tr ',' ' '); do
    done=0
    total=0
    for v in bingx; do
      for f in 2024PARTIAL 2025 2026YTD; do
        total=$((total + 1))
        [ -f "research_state/c27_ckpt_${arm}_${v}_${f}_${TS}.json" ] && done=$((done + 1))
      done
    done
    echo "  ${arm}: ${done}/${total}"
  done
fi

echo "--- artifacts ---"
for a in c27_prereg c27_decision_verdict_CONSOLIDATED; do
  [ -f "research_state/${a}_${TS}.json" ] && echo "  present: ${a}_${TS}.json" || echo "  missing: ${a}_${TS}.json"
done
IFS=',' read -ra ARM_LIST <<< "$ARMS"
for arm in "${ARM_LIST[@]}"; do
  [ -f "research_state/c27_decision_verdict_${arm}_${TS}.json" ] && echo "  present: c27_decision_verdict_${arm}_${TS}.json" || echo "  missing: c27_decision_verdict_${arm}_${TS}.json"
done

echo "--- gate ---"
if [ -x "$PY" ] && [ -f scripts/verify_c27_focus_campaign.py ]; then
  PYTHONPATH=. "$PY" scripts/verify_c27_focus_campaign.py 2>&1 | head -12
else
  echo "  missing venv ($PY) or gate script; run: bash scripts/bootstrap_env.sh"
fi
