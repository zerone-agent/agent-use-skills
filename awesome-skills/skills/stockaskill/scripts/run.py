"""Unified CLI entry point for the stockaskill stock selection system.

Provides commands for stock analysis, diagnosis, market scanning, portfolio
building, backtesting, and data synchronization. All commands follow a
local-first pattern: sync missing data, then read from cache.

Usage:
    python stockaskill/scripts/run.py diagnose 600519 --market A --level quick
    python stockaskill/scripts/run.py screen --market A --top 20
    python stockaskill/scripts/run.py sync symbol 600519 --market A --days 365
"""

# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "akshare>=1.10.0",
#     "efinance>=0.5.0",
#     "baostock>=0.8.8",
#     "duckdb>=1.1.0",
#     "pandas>=2.0.0",
#     "numpy>=1.24.0",
#     "scipy>=1.10.0",
#     "yfinance>=0.2.0",
# ]
# ///

import sys
from pathlib import Path


# Force UTF-8 output for CJK support on Windows CLI
def _setup_windows_encoding() -> None:
    if sys.platform == "win32":
        import io

        stdout_enc = getattr(sys.stdout, "encoding", "").lower()
        if hasattr(sys.stdout, "buffer") and stdout_enc != "utf-8":
            sys.stdout = io.TextIOWrapper(
                sys.stdout.buffer, encoding="utf-8", errors="replace"
            )
        stderr_enc = getattr(sys.stderr, "encoding", "").lower()
        if hasattr(sys.stderr, "buffer") and stderr_enc != "utf-8":
            sys.stderr = io.TextIOWrapper(
                sys.stderr.buffer, encoding="utf-8", errors="replace"
            )


_scripts_root = str(Path(__file__).resolve().parent)
if _scripts_root not in sys.path:
    sys.path.insert(0, _scripts_root)

# Import command handlers from the commands package after the shared
# interpreter check; the compatibility helper lives in cli.py.
from cli import _require_supported_python, build_parser  # noqa: E402

_require_supported_python()

from commands import (  # noqa: E402
    cmd_backtest,
    cmd_cache,
    cmd_diagnose,
    cmd_fetch,
    cmd_market_regime,
    cmd_portfolio,
    cmd_risk_alert,
    cmd_route,
    cmd_scheduler,
    cmd_scorecard,
    cmd_screen,
    cmd_status,
    cmd_sync,
    cmd_theme_scan,
    cmd_thesis,
    cmd_track,
    cmd_workflow,
)
from commands._common import _is_json_mode, json_stdout_guard  # noqa: E402


def main() -> None:
    """Run the CLI argument parser and dispatch to the appropriate handler."""
    _setup_windows_encoding()
    parser = build_parser(
        cmd_route=cmd_route,
        cmd_workflow=cmd_workflow,
        cmd_scorecard=cmd_scorecard,
        cmd_thesis=cmd_thesis,
        cmd_theme_scan=cmd_theme_scan,
        cmd_diagnose=cmd_diagnose,
        cmd_screen=cmd_screen,
        cmd_portfolio=cmd_portfolio,
        cmd_market_regime=cmd_market_regime,
        cmd_risk_alert=cmd_risk_alert,
        cmd_fetch=cmd_fetch,
        cmd_sync=cmd_sync,
        cmd_status=cmd_status,
        cmd_backtest=cmd_backtest,
        cmd_scheduler=cmd_scheduler,
        cmd_cache=cmd_cache,
        cmd_track=cmd_track,
    )
    args = parser.parse_args()
    is_json = _is_json_mode(args)
    try:
        with json_stdout_guard(is_json):
            args.func(args)
    except Exception as exc:
        if is_json:
            import json

            print(json.dumps({"error": str(exc)}, ensure_ascii=False))
            raise SystemExit(1) from exc
        raise


if __name__ == "__main__":
    main()
