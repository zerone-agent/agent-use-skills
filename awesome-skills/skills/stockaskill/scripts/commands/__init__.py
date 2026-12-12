"""CLI command handlers — split from monolithic run.py.

Only handlers registered in cli.py are re-exported here. Internal helpers
remain importable from their own modules for tests and workflows.
"""

from commands.analyze import cmd_analyze, cmd_deep_diagnose, cmd_diagnose
from commands.backtest import cmd_backtest
from commands.market_regime import cmd_market_regime, cmd_risk_alert
from commands.portfolio import cmd_portfolio
from commands.route import cmd_route, cmd_workflow
from commands.scan import cmd_scan
from commands.scheduler import cmd_cache, cmd_scheduler, cmd_track
from commands.scorecard import cmd_scorecard
from commands.screen import cmd_screen
from commands.sync import cmd_fetch, cmd_status, cmd_sync
from commands.theme import cmd_theme_scan
from commands.thesis import cmd_thesis

__all__ = [
    # Route/workflow
    "cmd_route",
    "cmd_workflow",
    # Scorecard/thesis
    "cmd_scorecard",
    "cmd_thesis",
    # Theme
    "cmd_theme_scan",
    # Analyze/diagnose
    "cmd_analyze",
    "cmd_diagnose",
    "cmd_deep_diagnose",
    # Scan
    "cmd_scan",
    "cmd_screen",
    # Portfolio
    "cmd_portfolio",
    # Sync
    "cmd_fetch",
    "cmd_sync",
    "cmd_status",
    # Backtest
    "cmd_backtest",
    # Market regime
    "cmd_market_regime",
    "cmd_risk_alert",
    # Scheduler
    "cmd_scheduler",
    "cmd_cache",
    "cmd_track",
]
