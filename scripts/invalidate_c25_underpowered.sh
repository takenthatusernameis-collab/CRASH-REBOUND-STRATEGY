#!/usr/bin/env bash
# Remove only C25 primary-arm checkpoints that violate the pre-registered 20k
# permutation floor, plus dependent artifacts that must be regenerated.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
PY="$REPO/.venv/bin/python"
STATE="$REPO/research_state"
TS="20261119T045500Z"
PRIMARY_ARM="cost_taker_funding"
MIN_PERM="20000"

if [ ! -x "$PY" ]; then
  echo "missing venv: $PY" >&2
  exit 2
fi

removed=0
for venue in binance_um mexc bitget; do
  for fold in 2023 2024 2025 2026YTD; do
    ckpt="$STATE/c25_ckpt_${PRIMARY_ARM}_${venue}_${fold}_${TS}.json"
    [ -f "$ckpt" ] || continue
    perm="$("$PY" - "$ckpt" <<'EOF'
import json, sys
p = sys.argv[1]
try:
    d = json.load(open(p))
    v = ((d.get("episode") or {}).get("temporal_edge_permutation") or {}).get("draws_evaluated")
    print("" if v is None else str(int(v)))
except Exception:
    print("invalid")
EOF
)"
    if [ "$perm" = "invalid" ] || [ -z "$perm" ] || [ "$perm" -lt "$MIN_PERM" ]; then
      rm -f "$ckpt"
      rm -f "$STATE/c25_${PRIMARY_ARM}_${venue}_${fold}_fold_battery_${TS}.json"
      rm -f "$STATE/c25_${PRIMARY_ARM}_${venue}_${fold}_fold_episode_edge_${TS}.json"
      rm -f "$STATE/c25_${PRIMARY_ARM}_${venue}_${fold}_fold_placebo_${TS}.json"
      rm -f "$STATE/c25_tmp_census_${PRIMARY_ARM}_${venue}_${fold}_${TS}.json"
      rm -f "$STATE"/c25_partial_perm_${PRIMARY_ARM}_${venue}_${fold}_${TS}_chunk*.json
      rm -f "$STATE"/c25_partial_placebo_${PRIMARY_ARM}_${venue}_${fold}_${TS}_chunk*.json
      echo "invalidated ${PRIMARY_ARM}/${venue}/${fold} (perm=${perm:-unknown})"
      removed=$((removed + 1))
    fi
  done
done

if [ "$removed" -gt 0 ]; then
  rm -f "$STATE/c25_decision_verdict_${PRIMARY_ARM}_${TS}.json"
  rm -f "$STATE/c25_decision_verdict_CONSOLIDATED_${TS}.json"
  rm -f "$STATE/c25_decision_verdict_CONSOLIDATED.json"
fi

echo "invalidated_cells=${removed}"