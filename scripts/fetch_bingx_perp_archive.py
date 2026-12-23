#!/usr/bin/env python3
"""C27 data acquisition — BingX USDT-perpetual 1h OHLCV into a verifiable cache.

WHY THIS EXISTS
---------------
C27's successor venue is BingX perpetual swap (bingx_swap). The original KuCoin
prereg was closed out with CLOSEOUT_RETENTION_BLOCKED: the stage-0 KuCoin leg
measured SPOT candles, and the futures-correct probe showed KuCoin futures ignores
window parameters and returns only the latest 200 bars, so it cannot serve 2023.
Bybit is geo-blocked (403). BingX swap is the only probed never-used USDT-perp
venue with pre-2025 history: empty 2023-01..2024-01, data from ~2024-04-27, and
48/48 bars in 2024-06, 2024-10, 2025-06 and 2026-06 windows.

This script downloads REAL exchange-published 1h OHLCV for the spec universe,
records the exact endpoint/pagination/coverage/provenance, and never fabricates or
gap-fills bars. Symbols not listed/continuous for the full resolved window are
recorded incomplete and excluded by derive_verified_universe.py — never
zero-filled or substituted.

BingX swap public REST (no auth):
    GET https://open-api.bingx.com/openApi/swap/v2/quote/klines
        ?symbol=<SYM>-USDT&interval=1h&startTime=<ms>&endTime=<ms>&limit=1000
    -> {"code":0,"msg":"","data":[{"open":..,"close":..,"high":..,"low":..,
        "volume":..,"time":<ms>}, ...]}
The endpoint caps at ~1000 bars/call, so we page FORWARD in <=900h windows.
``volume`` is BASE-coin volume (e.g. BTC units), matching the repo candle schema;
quote volume is derived as volume*close.

OUTPUT (cache layout consumed by the C27 loader / derive_verified_universe.py)
------------------------------------------------------------------------------
    <out>/candles/<SYM>.json   normalized candles (timestamp ms, OHLC, volume,
                               timestamp_ms, quote_volume_usd, raw_volume)
    <out>/provenance.json   manifest with first_continuous_bar, per-symbol
                               coverage, pagination log, taker bps (recorded,
                               never guessed), synthetic_check=false
    <out>/SOURCE.json       same manifest (archive-convention alias)

The C27 prereg leaves taker_bps null until acquisition records the OFFICIAL
BingX fee schedule. Pass --taker-bps/--taker-bps-source only with a real,
documented source; otherwise the manifest records null + the blocker and the
C27 gate fails closed rather than trusting a guess.

Run (from repo root):
    PYTHONPATH=. .venv/bin/python scripts/fetch_bingx_perp_archive.py \
        --symbols BTC ETH SOL ... \
        --start 2024-04-27T10:00:00Z --end 2026-09-28T23:00:00Z \
        --out research_state/cache/bingx_1h_20240427_20260928
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    import requests
except Exception:  # pragma: no cover
    requests = None  # type: ignore

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.acquire_exchange_archive import (  # noqa: E402
    DEFAULT_USER_AGENT,
    _dt_to_ms,
    _ms_to_iso,
    _parse_iso,
    analyze_coverage,
)
from scripts.fetch_hyperliquid_candles import (  # noqa: E402
    analyze_symbol_volume_coverage,
)
from src.data.provenance import expected_hourly_bars  # noqa: E402

BINGX_KLINE_URL = "https://open-api.bingx.com/openApi/swap/v2/quote/klines"
QUOTE = "USDT"
SOURCE_LABEL = "bingx_public_swap_v2_quote_klines_1h"
MAX_WINDOW_HOURS = 900  # stay under the ~1000 bar/call cap


def bingx_instrument(symbol: str, quote: str = QUOTE) -> str:
    return f"{symbol.upper()}-{quote.upper()}"


def _ohlc_ok(o: float, h: float, l: float, c: float) -> bool:
    return (h >= max(o, c) and l <= min(o, c) and h >= l and min(o, h, l, c) > 0)


def normalize_bingx_row(row: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Normalize one BingX kline row to the repo candle schema.

    BingX ``volume`` is base-coin volume; quote volume is derived as volume*close.
    """
    try:
        ts_ms = int(row["time"])
        o, h, l, c = (float(row["open"]), float(row["high"]),
                      float(row["low"]), float(row["close"]))
        vol = float(row.get("volume") or 0.0)
    except (KeyError, TypeError, ValueError):
        return None
    if not _ohlc_ok(o, h, l, c):
        return None
    return {
        "timestamp": ts_ms,
        "open": o,
        "high": h,
        "low": l,
        "close": c,
        "volume": vol,
        "timestamp_ms": ts_ms,
        "quote_volume_usd": vol * c,
        "raw_volume": vol,
    }


def bingx_kline_page(symbol: str, start_ms: int, end_ms: int, session, timeout: int,
                     retries: int = 4) -> List[Dict[str, Any]]:
    """One BingX kline page for [start_ms, end_ms] (ms)."""
    params = {
        "symbol": bingx_instrument(symbol),
        "interval": "1h",
        "startTime": str(int(start_ms)),
        "endTime": str(int(end_ms)),
        "limit": 1000,
    }
    last_err: Optional[Exception] = None
    for attempt in range(retries):
        try:
            resp = session.get(BINGX_KLINE_URL, params=params, timeout=timeout)
            if resp.status_code != 200:
                raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:160]}")
            body = resp.json()
            if body.get("code") not in (0, "0", None):
                raise RuntimeError(f"BingX code={body.get('code')} msg={body.get('msg')}")
            data = body.get("data")
            if not isinstance(data, list):
                raise RuntimeError(f"unexpected BingX payload: {str(body)[:160]!r}")
            return data
        except Exception as exc:  # noqa: BLE001
            last_err = exc
            time.sleep(1.0 * (attempt + 1))
    raise RuntimeError(f"BingX page fetch failed for {symbol} [{start_ms},{end_ms}]: {last_err}")


def bingx_fetch_range(symbol: str, start_ms: int, end_ms: int, session, timeout: int,
                     window_hours: int = MAX_WINDOW_HOURS, sleep_s: float = 0.2,
                     retries: int = 4) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    """Page forward in <=900h windows so every hourly bar in [start_ms,end_ms] is covered.

    Returns (ordered_candles, meta). Empty windows are recorded, never fabricated.
    """
    window = min(int(window_hours), MAX_WINDOW_HOURS)
    step_ms = window * 3_600_000
    # BingX treats endTime as EXCLUSIVE (and startTime inclusive). Page with
    # exclusive end bounds and advance to that bound so every hour is fetched
    # exactly once with no boundary holes.
    api_end_excl = end_ms + 3_600_000  # one past the last desired inclusive bar
    candles: Dict[int, Dict[str, Any]] = {}
    cursor_ms = start_ms
    pages = 0
    empty_windows = 0
    while cursor_ms < api_end_excl and pages < 100_000:
        page_end_excl = min(cursor_ms + step_ms, api_end_excl)
        rows = bingx_kline_page(symbol, cursor_ms, page_end_excl, session, timeout,
                               retries=retries)
        pages += 1
        kept = 0
        for r in rows:
            if not isinstance(r, dict):
                continue
            try:
                ts_ms = int(r["time"])
            except (KeyError, TypeError, ValueError):
                continue
            if ts_ms < start_ms or ts_ms > end_ms or ts_ms in candles:
                continue
            candle = normalize_bingx_row(r)
            if candle is None:
                continue
            candles[ts_ms] = candle
            kept += 1
        if kept == 0:
            empty_windows += 1
        if sleep_s:
            time.sleep(sleep_s)
        cursor_ms = page_end_excl
    ordered = [candles[k] for k in sorted(candles)]
    meta = {
        "venue": "bingx",
        "instrument": bingx_instrument(symbol),
        "endpoint": f"GET {BINGX_KLINE_URL} (interval=1h, startTime/endTime ms, limit=1000)",
        "bar": "1H",
        "pages_fetched": pages,
        "empty_windows": empty_windows,
        "window_hours": window,
        "rows_deduped": len(ordered),
        "pagination": f"forward <={window}h exclusive-end pages; BingX caps ~1000 bars/call; no boundary holes",
        "volume_normalization": "volume is base-coin; quote_volume_usd = volume*close",
    }
    return ordered, meta


def _empty_coverage() -> Dict[str, Any]:
    return {
        "observed_in_window_bars": 0, "expected_hourly_bars": None,
        "complete_for_target_window": False, "gap_count": None,
        "first_timestamp": None, "last_timestamp": None,
        "first_timestamp_ms": None, "last_timestamp_ms": None,
    }


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description="Acquire BingX USDT-perp 1h OHLCV into a verifiable cache (C27 new-venue data).")
    ap.add_argument("--symbols", nargs="+", required=True, help="Base symbols, e.g. BTC ETH SOL")
    ap.add_argument("--start", default="2024-04-27T10:00:00Z")
    ap.add_argument("--end", default="2026-09-28T23:00:00Z")
    ap.add_argument("--out", required=True,
                    help="Cache dir to write candles/<SYM>.json + provenance.json into")
    ap.add_argument("--window-hours", type=int, default=MAX_WINDOW_HOURS)
    ap.add_argument("--sleep", type=float, default=0.2, help="Seconds between API pages")
    ap.add_argument("--timeout", type=int, default=30)
    ap.add_argument("--retries", type=int, default=4)
    ap.add_argument("--user-agent", default=DEFAULT_USER_AGENT)
    ap.add_argument("--taker-bps", type=float, default=None,
                    help="Recorded BingX taker fee in bps (only with a real fee-schedule source)")
    ap.add_argument("--taker-bps-source", default=(
        "NOT_RECORDED: no public BingX fee-schedule endpoint was reachable at acquisition; "
        "never guessed. C27 gate fails closed until the official fee schedule is recorded."))
    ap.add_argument("--allow-incomplete", action="store_true",
                    help="Write cache even if some symbols are incomplete (still reported)")
    ap.add_argument("--force", action="store_true",
                    help="Exit 0 even when coverage is incomplete")
    return ap


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    if requests is None:
        print("BLOCKER: requests is required (pip install requests)", file=sys.stderr)
        return 2
    start, end = _parse_iso(args.start), _parse_iso(args.end)
    start_ms, end_ms = _dt_to_ms(start), _dt_to_ms(end)
    out_dir = Path(args.out)
    if not out_dir.is_absolute():
        out_dir = REPO_ROOT / out_dir
    candles_dir = out_dir / "candles"
    candles_dir.mkdir(parents=True, exist_ok=True)

    session = requests.Session()
    session.headers.update({"User-Agent": args.user_agent, "Accept": "application/json"})

    symbol_report: Dict[str, Any] = {}
    all_complete = True
    for symbol in args.symbols:
        sym = symbol.upper()
        started = time.time()
        try:
            candles, meta = bingx_fetch_range(
                sym, start_ms, end_ms, session, args.timeout,
                window_hours=args.window_hours, sleep_s=args.sleep, retries=args.retries,
            )
        except Exception as exc:  # noqa: BLE001
            symbol_report[sym] = {"symbol": sym, "status": "error",
                                  "error": f"{type(exc).__name__}: {exc}"}
            all_complete = False
            print(f"{sym}: ERROR {type(exc).__name__}: {exc}")
            continue
        cov = analyze_coverage(candles, start, end) if candles else _empty_coverage()
        volcov = (analyze_symbol_volume_coverage(candles, 5_000_000.0)
                  if candles else None)
        payload = json.dumps(candles, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        sha = hashlib.sha256(payload).hexdigest()
        path = candles_dir / f"{sym}.json"
        path.write_bytes(payload)
        status = "ok" if cov["complete_for_target_window"] else "incomplete"
        if status != "ok":
            all_complete = False
        symbol_report[sym] = {
            "symbol": sym, "status": status, "venue": "bingx",
            "instrument": meta["instrument"], "endpoint": meta["endpoint"],
            "bar": meta["bar"], "pages_fetched": meta["pages_fetched"],
            "empty_windows": meta["empty_windows"],
            "rows_written": len(candles), "sha256": sha,
            "cache_path": str(path.relative_to(REPO_ROOT)) if str(path).startswith(str(REPO_ROOT)) else str(path),
            "source": SOURCE_LABEL,
            "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
            "retrieval_seconds": round(time.time() - started, 2),
            "coverage": cov,
            "volume_coverage": volcov,
            "synthetic_check": {"is_synthetic": False, "reason": "bingx_public_exchange_download"},
        }
        print(f"{sym}: {status} {cov['observed_in_window_bars']}/{cov['expected_hourly_bars']} "
              f"gaps={cov['gap_count']} first={cov['first_timestamp']} last={cov['last_timestamp']}")

    first_times = [v["coverage"]["first_timestamp_ms"] for v in symbol_report.values()
                   if v.get("coverage") and v["coverage"].get("first_timestamp_ms") is not None]
    first_continuous_bar = min(first_times) if first_times else None

    manifest = {
        "schema_version": 1,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "run_type": "data_acquisition_provenance",
        "real_market_data_intended": True,
        "fabricated_data": False,
        "real_market_data": True,
        "performance_evidence": False,
        "is_hyperliquid_venue_data": False,
        "source": {
            "kind": "external_exchange",
            "venue": "bingx",
            "market_type": "perpetual_swap",
            "endpoint": BINGX_KLINE_URL,
            "source_label": SOURCE_LABEL,
        },
        "request_params": {
            "interval": "1h",
            "start_ms": start_ms,
            "end_ms": end_ms,
            "symbols": [s.upper() for s in args.symbols],
            "window_hours": min(args.window_hours, MAX_WINDOW_HOURS),
            "taker_bps": args.taker_bps,
            "taker_bps_source": args.taker_bps_source,
        },
        "venue_note": (
            "REAL BingX perpetual-swap USDT-quoted 1h OHLCV, non-synthetic, cross-venue vs "
            "the Hyperliquid spec. NOT Hyperliquid candles and must never be relabelled as "
            "Hyperliquid performance evidence (is_hyperliquid_venue_data=false). "
            "BingX retention begins ~2024-04-27; 2023 is unavailable by exchange retention, "
            "so the C27 2024PARTIAL fold starts at first_continuous_bar (coverage only)."
        ),
        "target_window": {"start": start.isoformat(), "end": end.isoformat(),
                          "expected_hourly_bars": expected_hourly_bars(args.start, args.end)},
        "first_continuous_bar": (_ms_to_iso(first_continuous_bar) if first_continuous_bar else None),
        "taker_bps": args.taker_bps,
        "taker_bps_source": args.taker_bps_source,
        "symbols": symbol_report,
        "summary": {
            "symbols_requested": len(args.symbols),
            "symbols_complete": sum(1 for v in symbol_report.values() if v.get("status") == "ok"),
            "all_complete": all_complete,
        },
    }
    (out_dir / "provenance.json").write_text(json.dumps(manifest, indent=2) + "\n")
    (out_dir / "SOURCE.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Wrote {len(symbol_report)} symbol files + provenance.json -> {out_dir}")
    if not all_complete and not args.force:
        print("INCOMPLETE: some symbols lack full-window coverage; see provenance.json "
              "(use --force to exit 0)", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())