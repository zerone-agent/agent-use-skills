"""Shared constants, helpers, and imports for CLI command handlers."""

import argparse
import contextlib
import io
import json
import sys
from typing import Iterator, Optional, TextIO

from config import load_config

load_config()

_DEFAULT_BADGE = "--"
_SCORE_BADGES = [(65, "##"), (35, "==")]
_JSON_STDOUT: Optional[TextIO] = None


def _is_json_mode(args: argparse.Namespace) -> bool:
    """Return True when CLI was invoked with --json or --format json."""
    return bool(getattr(args, "json", False) or getattr(args, "format", "") == "json")


@contextlib.contextmanager
def json_stdout_guard(enabled: bool) -> Iterator[None]:
    """Suppress decorative stdout writes in JSON mode and preserve real stdout."""
    global _JSON_STDOUT
    if not enabled:
        yield
        return
    prev_out = _JSON_STDOUT
    _JSON_STDOUT = sys.stdout
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            yield
    finally:
        _JSON_STDOUT = prev_out


from data_engine import (  # noqa: E402
    get_etf_pool,
    get_stock_pool,
    is_api_limit_exhausted,
)
from market_regime import analyze_market_regime  # noqa: E402
from report_generator import save_markdown, save_report  # noqa: E402


def _print_api_usage() -> None:
    """Print which upstream APIs are currently rate-limited."""
    if is_api_limit_exhausted():
        print(
            "[INFO] One or more upstream APIs are rate-limited today. "
            "Data shown is from cache. Retry after the rate limit window passes.",
            flush=True,
        )


def _badge(score: float) -> str:
    """Return a compact badge for a numeric score."""
    for threshold, b in _SCORE_BADGES:
        if score >= threshold:
            return b
    return _DEFAULT_BADGE


def _cmd_output(args: argparse.Namespace) -> tuple:
    """Extract common output args from any cmd_* handler.

    Returns (output_dir, fmt).
    """
    output_dir = getattr(args, "output_dir", "reports")
    fmt = getattr(args, "format", "both")
    if getattr(args, "json", False):
        fmt = "json"
    return (output_dir, fmt)


def _cmd_error(msg: str, show_traceback: bool = False) -> None:
    """Print error to stderr, optionally with traceback."""
    print(msg, file=sys.stderr)
    if show_traceback:
        import traceback

        traceback.print_exc(file=sys.stderr)


def _emit_json(payload: dict) -> None:
    """Write a minified JSON payload to the preserved stdout."""
    target = _JSON_STDOUT if _JSON_STDOUT is not None else sys.stdout
    print(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":"), default=str),
        file=target,
    )


def _save_report(
    name: str,
    fmt: str,
    output_dir: str,
    data: Optional[dict] = None,
    md: Optional[str] = None,
    metadata: Optional[dict] = None,
) -> None:
    """Save reports, or stream minified JSON without touching disk in JSON mode.

    Args:
        name: Report name used for file output.
        fmt: Output format: ``json``, ``md``, ``both``, or ``none``.
        output_dir: Directory for file-based formats.
        data: Structured payload for JSON formats.
        md: Markdown text for Markdown formats.
        metadata: Optional report metadata for file-based JSON reports.
    """
    if fmt == "none":
        return
    if fmt == "json":
        if data is not None:
            _emit_json(data)
        return
    if fmt == "both" and data is not None:
        save_report(data, name, output_dir=output_dir, metadata=metadata)
    if fmt in ("md", "both") and md is not None:
        save_markdown(md, name, output_dir=output_dir)


def _emit_json_error(message: str) -> None:
    """Emit a JSON error payload when the caller requested JSON output."""
    _emit_json({"error": message})


def _fail_or_print(args: argparse.Namespace, message: str) -> None:
    """Report a command failure as JSON in JSON mode, otherwise to stderr."""
    if _is_json_mode(args):
        _emit_json_error(message)
    else:
        print(message, file=sys.stderr)


def _print_pool_summary(market: str) -> None:
    """Print a concise summary of a refreshed pool."""
    if market == "FUND":
        pool = get_etf_pool()
    else:
        pool = get_stock_pool(market)
    if not pool:
        print(f"  {market}: 0 entries (no data)")
        return
    total = len(pool)
    labels = sorted(r.get("updated_at", "") for r in pool if r.get("updated_at"))
    updated_at = labels[-1] if labels else "?"
    name = {
        "A": "A 股",
        "HK": "港股",
        "US": "美股",
        "FUND": "ETF",
    }.get(market, market)
    parts = [f"{total} 只"]
    if market != "FUND":
        dates = sorted(
            str(r.get("list_date", "")).strip()
            for r in pool
            if str(r.get("list_date", "")).strip()
        )
        if dates:
            parts.append(f"最早={dates[0]}, 最晚={dates[-1]}")
    print(f"  {name}: {', '.join(parts)} (updated={updated_at})")


def _safe_market_regime(market: str) -> dict:
    """Return a best-effort market regime analysis."""
    try:
        return analyze_market_regime(market)
    except Exception as exc:
        return {
            "market": market,
            "status": "error",
            "score": 50.0,
            "posture": "neutral",
            "posture_label": "中性",
            "risk_budget": 1.0,
            "new_positions_allowed": True,
            "reasons": [f"market_regime_error: {exc}"],
            "breadth": {},
            "technical": {},
        }
