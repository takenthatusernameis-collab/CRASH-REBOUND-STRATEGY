#!/usr/bin/env bash
# Durable foreground wrapper for the C31 next-focus campaign.
#
# C31 is the mandatory same-session successor on C30 ACCEPTANCE: PASS in the
# `C24 -> C25 -> C26 -> C27 -> C28 -> C29 -> C30 -> C31+` heavy queue. No C31 cell
# may run until C30 ACCEPTANCE: PASS and the per-venue holdout-window archive
# manifests (2026-09-29 -> 2026-11-21) are acquired; this wrapper enforces nothing
# itself (the campaign runner refuses heavy compute until those gates exist) but
# launches the canonical C31 resume run durably so it survives session/turn
# boundaries.
#
# This script does NOT daemonize. Launch it with the harness background-process
# tool using persistent=true so the runner survives session/turn boundaries:
#
#   background_process start command="bash scripts/run_c31_durable.sh --direction c31-a" persistent=true
#
# It refuses to start a duplicate runner, requires the durable venv, and tees
# output to a timestamped log under research_state/.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
PY="$REPO/.venv/bin/python"
TS="$(date -u +%Y%m%dT%H%M%SZ)"
LOG="$REPO/research_state/c31_run_${TS}.log"

if [ ! -x "$PY" ]; then
  # Fresh CI job / new worktree: .venv is gitignored, so the first session of a
  # job has no venv. Bootstrap here instead of exiting, so the documented
  # one-command launch works on the first session after the predecessor gate
  # PASSes. Fixed 2026-11-21T10:30:00Z.
  echo "[c31-launch] missing venv at $PY; bootstrapping (scripts/bootstrap_env.sh)" >&2
  if ! bash "$REPO/scripts/bootstrap_env.sh"; then
    echo "[c31-launch] ERROR: bootstrap_env.sh failed; cannot start the runner." >&2
    exit 1
  fi
fi

DIRECTION=""
ARGS=()
# While-loop parser (status_c28.sh pattern). The old for-loop over "$@" leaked
# the --direction value into ARGS (fixed 2026-12-12), so the campaign runner
# received a stray positional and its strict argparse exited before any cell.
while [ $# -gt 0 ]; do
  case "$1" in
    --direction)
      if [ $# -lt 2 ]; then
        echo "[c31-launch] ERROR: --direction requires a value" >&2
        exit 1
      fi
      DIRECTION="$2"; shift 2 ;;
    --direction=*) DIRECTION="${1#*=}"; shift ;;
    *) ARGS+=("$1"); shift ;;
  esac
done

if [ -z "$DIRECTION" ]; then
  echo "[c31-launch] ERROR: --direction <c31-a> is required" >&2
  exit 1
fi

. "$REPO/scripts/runner_alive.sh"
if runner_alive "run_c31_campaign.py --direction ${DIRECTION} --jobs"; then
  echo "[c31-launch] canonical C31 runner already active for ${DIRECTION}; not starting a duplicate."
  runner_ps "run_c31_campaign.py"
  exit 0
fi

echo "[c31-launch] starting canonical C31 resume run (${DIRECTION}) -> $LOG"
export PYTHONPATH=.
# Intra-cell draw durability: permutation/placebo draws checkpoint every 500
# subsets and resume bit-identically after an environment loss (~5 min max loss)
# instead of restarting the whole ~3.2 h cell. Set C25_DRAW_RESUME=0 for a
# monolithic (non-resumable) audit run; results are identical either way.
export C25_DRAW_RESUME="${C25_DRAW_RESUME:-1}"
export C25_DRAW_CHUNK="${C25_DRAW_CHUNK:-500}"
exec "$PY" -u scripts/run_c31_campaign.py --direction "${DIRECTION}" --jobs 4 --resume "${ARGS[@]+"${ARGS[@]}"}" 2>&1 | tee "$LOG"
