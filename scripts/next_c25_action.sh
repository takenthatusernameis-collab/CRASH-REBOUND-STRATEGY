#!/usr/bin/env bash
# Session entry probe for the C25 -> C26 -> C27 heavy queue.
#
# Purpose: collapse "read the handoff, run three scripts, reason about the gate"
# into one command that prints exactly one ACTION line and, where possible, the
# exact command to run next. It never launches, never kills, never blocks, and
# never writes campaign state. It is safe to run at the top of every session.
#
# Two bottlenecks this file removes (fixed 2026-11-21T10:20Z):
#   1. It used to match "*ALIVE*" against the status line, so the string
#      "RUNNER: NOT ALIVE" was read as ALIVE and the probe told a fresh session
#      to do nothing while the runner was dead. Dead-runner detection now runs
#      first and matches the explicit NOT ALIVE token.
#   2. It used to derive pacing from scripts/eta_c25.sh, which exits 1 when the
#      durable venv is missing (every fresh CI job starts without .venv). That
#      made remaining=0 -> wake_after=0s and hid the real 48-cell backlog.
#      Remaining cells are now counted from on-disk checkpoints in pure bash, so
#      pacing and the resume decision work with or without a venv.
#   3. It used to derive runner liveness by running the whole status_c25.sh
#      (54 python heredocs + verifier at normal priority) and keeping only the
#      RUNNER line, then re-running both verifiers at normal priority — stealing
#      saturated cores from the ALIVE runner on every session entry. Liveness
#      now comes from runner_alive.sh directly (pure ps/awk), and only the two
#      gate greps + anchor run, all nice -n 19. Fixed 2026-12-11.
#   4. It used to prescribe wake_after=8h/4h, but the CI job ceiling is 360 min
#      (controller cutoff 355 min), so those wakeups could never fire and every
#      session armed a dead reminder believing a re-check was scheduled. Pacing
#      is now capped at <=55m; the durable scheduler is the CI */5 cron +
#      controller successor sessions, never the wakeup. Fixed 2026-12-11.
#   5. The successor cascade dead-ended after C26: with C25+C26 PASS it emitted
#      PROBE_AND_LAUNCH_C27 forever, C28+ had no branch, and it told successors
#      nothing about C27's missing KuCoin data precondition (the runner exits
#      instantly without cache+universe). The cascade below now walks
#      C26-single -> C27 (data-gated) -> C28-A -> ... -> C32-A -> complete.
#      Fixed 2026-12-12.
#
# Usage: bash scripts/next_c25_action.sh
set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
PY="$REPO/.venv/bin/python"
TS="20261119T045500Z"

echo "UTC: $(date -u +%Y-%m-%dT%H:%M:%SZ)"

# Cheap liveness only (2026-12-11 bottleneck 3): do NOT run all of
# status_c25.sh just for this line. runner_alive.sh is pure ps/awk.
. "$REPO/scripts/runner_alive.sh"
if runner_alive "run_c25_cost_fidelity_campaign.py"; then
  runner_line="ALIVE"
else
  runner_line="NOT ALIVE"
fi
have_venv=0
[ -x "$PY" ] && have_venv=1

if [ "$have_venv" -eq 1 ]; then
  gate_c25="$(nice -n 19 env PYTHONPATH=. "$PY" scripts/verify_c25_focus_campaign.py 2>/dev/null | grep -m1 '^C25 ACCEPTANCE:')"
  gate_c26="$(nice -n 19 env PYTHONPATH=. "$PY" scripts/verify_c26_focus_campaign.py 2>/dev/null | grep -m1 '^C26 ACCEPTANCE:')"
  anchor="$(nice -n 19 bash scripts/check_c25_anchor.sh 2>/dev/null | grep -m1 '^ANCHOR:')"
else
  gate_c25=""
  gate_c26=""
  anchor=""
fi

# --- remaining cells, counted from checkpoints (no venv required) ------------
real_remaining=0
skipped=0
for arm in cost_base cost_taker cost_taker_funding cost_stress; do
  for v in okx binance_um mexc bitget; do
    for f in 2023 2024 2025 2026YTD; do
      ck="research_state/c25_ckpt_${arm}_${v}_${f}_${TS}.json"
      if [ -f "$ck" ]; then
        if grep -q '"unavailable_funding": true' "$ck" 2>/dev/null; then
          skipped=$((skipped + 1))
        fi
      else
        # okx has no realized funding history (OKX_FUNDING_BLOCKED_BY_API_RETENTION):
        # the two funding arms are instant UNAVAILABLE_FUNDING skips, not compute.
        if [ "$v" = "okx" ] && { [ "$arm" = "cost_taker_funding" ] || [ "$arm" = "cost_stress" ]; }; then
          skipped=$((skipped + 1))
        else
          real_remaining=$((real_remaining + 1))
        fi
      fi
    done
  done
done

# In-flight draw chunks (research_state/c25_draw_ckpts/) are a finer progress
# signal than cell checkpoints: a cell mid-permutation has no cell ckpt yet.
# in_flight = newest chunk by mtime (ls -t). Fixed 2026-12-10T05:24Z: the old
# alphabetical `head -1` permanently reported cost_stress_mexc_2023 while the
# runner had moved on to cost_taker_funding_binance_um_2025, so successive
# handoffs copied a stale in-flight cell. Do not revert to alphabetical order.
inflight_chunks="$(ls research_state/c25_draw_ckpts/ 2>/dev/null | grep -c 'c25_partial_perm' || true)"
inflight_cell="$(ls -t research_state/c25_draw_ckpts/ 2>/dev/null | grep -m1 'c25_partial_perm' | grep -o 'c25_partial_perm_[a-z_]*_[a-z_]*_[0-9]*' | sed 's/^c25_partial_perm_//')"

echo "RUNNER: ${runner_line:-UNKNOWN}"
echo "GATE:   ${gate_c25:-C25 ACCEPTANCE: UNKNOWN$([ "$have_venv" -eq 1 ] || echo ' (no venv)')}"
echo "GATE:   ${gate_c26:-C26 ACCEPTANCE: UNKNOWN}"
if [ -n "$anchor" ]; then
  echo "ANCHOR: ${anchor#ANCHOR: }"
elif [ "$have_venv" -eq 1 ]; then
  echo "ANCHOR: UNKNOWN"
else
  echo "ANCHOR: UNKNOWN (no venv; bootstrap to enable the anchor check)"
fi
echo "PROGRESS: real_cells_remaining=${real_remaining} skipped_unavailable_funding=${skipped} draw_chunks_on_disk=${inflight_chunks} in_flight=${inflight_cell:-none}"

# --- pacing -------------------------------------------------------------------
# The tier is derived from ground truth (remaining cells), never from a guess.
# wake_after is capped at <=55m: the CI job ceiling is 360 min (controller cutoff
# 355 min incl. 5-min checkpoint reserve), so the old 8h/4h tiers could never
# fire inside the job that armed them. The durable re-check scheduler is the
# CI */5 * * * * cron + controller successor sessions; a wakeup here is only a
# same-session courtesy and must stay well inside the remaining job budget.
wake_after="55m"
wake_why=">6 cells left; re-check <=55m (360-min job ceiling caps pacing; CI cron is the durable scheduler)"
if [ "$real_remaining" -eq 0 ]; then
  wake_after="0s"
  wake_why="no real cells left; act in this turn, do not suspend"
elif [ "$real_remaining" -le 2 ]; then
  wake_after="30m"
  wake_why="<=2 cells left; re-check <=30m to catch the C25 gate near PASS (CI cron is the durable scheduler)"
elif [ "$real_remaining" -le 6 ]; then
  wake_after="45m"
  wake_why="<=6 cells left; re-check <=45m (CI cron is the durable scheduler)"
fi

echo "PACING: remaining=${real_remaining} draw_chunks=${inflight_chunks} wake_after=${wake_after} (${wake_why})"

emit() {
  echo "ACTION: $1"
  shift
  for line in "$@"; do echo "$line"; done
  exit 0
}

# --- successor cascade (C26 -> C32-A), entered only on predecessor PASS -------
# Fixed 2026-12-12: the old probe dead-ended in this block. With C25+C26 PASS it
# emitted PROBE_AND_LAUNCH_C27 forever (even after C27 PASS), C28+ had no branch
# at all, and the fall-through below would have told successors to RESUME_C25.
# Later gates are computed lazily (nice'd, read-only) only after every
# predecessor PASSes, so today's C25-PENDING entry stays exactly as cheap.
# The C27 branch also gained the data precondition it lacked: run_c27 exits
# immediately without the KuCoin cache+universe, which do not exist yet and,
# per 2026-12-12 futures-retention probes, cannot cover the 2023 fold on any
# probed venue (see HANDOFF.md). ACQUIRE_C27_KUCOIN_DATA_FIRST is that branch.
state_of() {  # $1 = raw "Cx ACCEPTANCE: ..." line -> PASS/FAIL/PENDING/UNKNOWN
  case "$1" in
    *"ACCEPTANCE: PASS"*) echo PASS ;;
    *"ACCEPTANCE: FAIL"*) echo FAIL ;;
    *"ACCEPTANCE: PENDING"*) echo PENDING ;;
    *) echo UNKNOWN ;;
  esac
}
gate_of() {  # $@ = verifier argv (after python); nice'd, read-only
  state_of "$(nice -n 19 env PYTHONPATH=. "$PY" "$@" 2>/dev/null | grep -m1 'ACCEPTANCE:' || true)"
}
launch_or_none() {  # $1 stage, $2 runner ps pattern, $3 launch cmd, $4 status cmd
  if runner_alive "$2"; then
    emit "NONE_$1_RUNNER_ALIVE" \
      "  Do not relaunch, do not kill, do not start the successor. Checkpoint progress is the only state."
  else
    emit "LAUNCH_$1" \
      "  background_process start command=\"$3\" persistent=true" \
      "  then: bash $4"
  fi
}

case "$gate_c25" in
  *"ACCEPTANCE: FAIL"*)
    emit "FIX_C25_INTEGRITY" \
      "  PYTHONPATH=. .venv/bin/python scripts/verify_c25_focus_campaign.py" \
      "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
    ;;
  *"ACCEPTANCE: PASS"*)
    c26_state="$(state_of "$gate_c26")"
    if [ "$c26_state" = FAIL ]; then
      emit "FIX_C26_INTEGRITY" \
        "  PYTHONPATH=. .venv/bin/python scripts/verify_c26_focus_campaign.py" \
        "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
    fi
    if [ "$c26_state" != PASS ]; then
      launch_or_none C26 "run_c26_path_fidelity_campaign.py --jobs" \
        "bash scripts/run_c26_durable.sh" "scripts/status_c26.sh"
    fi
    # C26 PASS -> C27 (data precondition first: cache dir + verified universe)
    c27_state="$(gate_of scripts/verify_c27_focus_campaign.py)"
    case "$c27_state" in
      FAIL)
        emit "FIX_C27_INTEGRITY" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_c27_focus_campaign.py" \
          "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
        ;;
      PASS) : ;;  # fall through to C28-A below
      *)
        if [ ! -d research_state/cache/kucoin_1h_multiyear_20230101_20260928 ] || [ ! -f research_state/universe_kucoin_multiyear_verified.json ]; then
          emit "ACQUIRE_C27_KUCOIN_DATA_FIRST" \
            "  run_c27_durable.sh would exit at once: load_kucoin_venue SystemExit (cache/universe missing)." \
            "  FUTURES RETENTION WALL (probed 2026-12-12; evidence in HANDOFF.md): KuCoin futures 1h starts" \
            "  ~2024-09, BingX near 2024, Gate caps at 10000 bars, Bybit geo-blocked; stage-0 probe used SPOT." \
            "  Do NOT substitute spot candles for the USDT-perp prereg; do NOT launch C27 blind." \
            "  Heavy task first: futures-correct retention probe + published verdict, then full-window" \
            "  futures acquisition + derive_verified_universe, or a superseding C27 prereg before compute." \
            "  Never fabricate data, never shorten folds silently, never edit a prereg to force PASS."
        fi
        launch_or_none C27 "run_c27_campaign.py --jobs" \
          "bash scripts/run_c27_durable.sh" "scripts/status_c27.sh"
        ;;
    esac
    # C27 PASS -> C28-A
    c28_state="$(gate_of scripts/verify_c28_focus_campaign.py --direction c28-a)"
    case "$c28_state" in
      FAIL)
        emit "FIX_C28_INTEGRITY" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_c28_focus_campaign.py --direction c28-a" \
          "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
        ;;
      PASS) : ;;  # fall through to C29-A below
      *)
        launch_or_none C28 "run_c28_campaign.py --direction c28-a --jobs" \
          "bash scripts/run_c28_durable.sh --direction c28-a" "scripts/status_c28.sh --direction c28-a"
        ;;
    esac
    # C28-A PASS -> C29-A
    c29_state="$(gate_of scripts/verify_c29_focus_campaign.py --direction c29-a)"
    case "$c29_state" in
      FAIL)
        emit "FIX_C29_INTEGRITY" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_c29_focus_campaign.py --direction c29-a" \
          "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
        ;;
      PASS) : ;;  # fall through to C30-A below
      *)
        launch_or_none C29 "run_c29_campaign.py --direction c29-a --jobs" \
          "bash scripts/run_c29_durable.sh --direction c29-a" "scripts/status_c29.sh --direction c29-a"
        ;;
    esac
    # C29-A PASS -> C30-A
    c30_state="$(gate_of scripts/verify_c30_focus_campaign.py --direction c30-a)"
    case "$c30_state" in
      FAIL)
        emit "FIX_C30_INTEGRITY" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_c30_focus_campaign.py --direction c30-a" \
          "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
        ;;
      PASS) : ;;  # fall through to C31-A below
      *)
        launch_or_none C30 "run_c30_campaign.py --direction c30-a --jobs" \
          "bash scripts/run_c30_durable.sh --direction c30-a" "scripts/status_c30.sh --direction c30-a"
        ;;
    esac
    # C30-A PASS -> C31-A
    c31_state="$(gate_of scripts/verify_c31_focus_campaign.py --direction c31-a)"
    case "$c31_state" in
      FAIL)
        emit "FIX_C31_INTEGRITY" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_c31_focus_campaign.py --direction c31-a" \
          "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
        ;;
      PASS) : ;;  # fall through to C32-A below
      *)
        launch_or_none C31 "run_c31_campaign.py --direction c31-a --jobs" \
          "bash scripts/run_c31_durable.sh --direction c31-a" "scripts/status_c31.sh --direction c31-a"
        ;;
    esac
    # C31-A PASS -> C32-A; C32-A PASS -> cascade complete (re-verify, relaunch nothing)
    c32_state="$(gate_of scripts/verify_c32_focus_campaign.py --direction c32-a)"
    case "$c32_state" in
      FAIL)
        emit "FIX_C32_INTEGRITY" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_c32_focus_campaign.py --direction c32-a" \
          "  fix only the failing integrity condition; never force PASS (see HANDOFF.md)"
        ;;
      PASS)
        emit "CASCADE_COMPLETE_REVERIFY" \
          "  PYTHONPATH=. .venv/bin/python scripts/session_gate.py  (must end 21/21 checks passed)" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_next_focus_campaign.py" \
          "  PYTHONPATH=. .venv/bin/python scripts/verify_campaign_evidence.py" \
          "  then refresh HANDOFF.md in place; relaunch nothing."
        ;;
      *)
        launch_or_none C32 "run_c32_campaign.py --direction c32-a --jobs" \
          "bash scripts/run_c32_durable.sh --direction c32-a" "scripts/status_c32.sh --direction c32-a"
        ;;
    esac
    ;;
esac

if [[ "$anchor" == *"MISMATCH"* ]]; then
  emit "P0_STOP_ANCHOR_MISMATCH" \
    "  bash scripts/check_c25_anchor.sh" \
    "  record evidence, stop the battery, fix the cause, resume once. Never relax floors or edit the prereg."
fi

# Dead runner first: "NOT ALIVE" contains the substring "ALIVE", so the old
# ordering silently swallowed every resume.
if [[ "$runner_line" == *"NOT ALIVE"* ]]; then
  if [ "$have_venv" -eq 0 ]; then
    emit "RESUME_C25" \
      "  .venv is missing (fresh CI job). run_c25_durable.sh now bootstraps it:" \
      "  background_process start command=\"bash scripts/run_c25_durable.sh\" persistent=true" \
      "  then: bash scripts/status_c25.sh"
  fi
  emit "RESUME_C25" \
    "  background_process start command=\"bash scripts/run_c25_durable.sh\" persistent=true" \
    "  then: bash scripts/status_c25.sh"
fi

if [[ "$runner_line" == *"ALIVE"* ]]; then
  emit "NONE_RUNNER_ALIVE" \
    "  The durable runner is the progress engine; do NOT relaunch/kill/start C26-C27/add CPU work." \
    "  Cheap checks only: bash scripts/check_c25_anchor.sh ; PYTHONPATH=. .venv/bin/python scripts/session_gate.py" \
    "  Then END the session cleanly. The CI */5 cron + controller successor session is the durable re-check scheduler; a same-session wakeup at wake_after (${wake_after}, <=55m courtesy cap) is optional and never the plan." \
    "  Do NOT busy-wait in-session (no 'sleep 540' loops); the persistent runner keeps computing across sessions."
fi

emit "RESUME_C25" \
  "  runner state unknown; re-run status_c25.sh before any launch" \
  "  background_process start command=\"bash scripts/run_c25_durable.sh\" persistent=true"