"""CLI command handlers for portfolio functionality."""

import argparse
import sys

from market_regime import summarize_market_regime
from report_generator import format_portfolio_summary

from commands._common import (
    _cmd_output,
    _safe_market_regime,
    _save_report,
)


def cmd_portfolio(args: argparse.Namespace) -> None:
    """Build an investment portfolio."""
    output_dir, fmt = _cmd_output(args)
    market = getattr(args, "market", "A") or "A"
    is_json = bool(
        getattr(args, "json", False) or getattr(args, "format", "") == "json"
    )

    if getattr(args, "optimize", False):
        target_cagr = getattr(args, "target_cagr", 0.08)
        max_drawdown = getattr(args, "max_drawdown", 0.05)
        top_k = getattr(args, "top_k", 5)
        years = getattr(args, "years", 3)
        capital = float(getattr(args, "capital", 1000000.0) or 1000000.0)
        if not is_json:
            print(
                f"Optimizing portfolio via SLSQP "
                f"(target CAGR>={target_cagr * 100:.1f}%, "
                f"MaxDD<={max_drawdown * 100:.1f}%, top_k={top_k}, "
                f"capital={capital:,.0f}, market={market})...",
                flush=True,
            )
        from portfolio.target_optimizer import TargetPortfolioOptimizer

        optimizer = TargetPortfolioOptimizer()
        result = optimizer.optimize(
            target_cagr=target_cagr,
            max_drawdown_limit=max_drawdown,
            top_k=top_k,
            market=market,
            lookback_years=years,
            capital=capital,
        )
        perf = result.get("performance", {})
        status_text = "YES" if perf.get("target_met") else "NO (Closest Frontier)"
        if not is_json:
            print(f"  Target Met: {status_text}")
            print(f"  Verified CAGR: {perf.get('cagr', 0) * 100:.2f}%")
            print(f"  Max Drawdown: {perf.get('max_drawdown', 0) * 100:.2f}%")
            print(f"  Sharpe Ratio: {perf.get('sharpe', 0):.2f}")
            oos = perf.get("out_of_sample")
            if oos:
                print(
                    f"  Out-of-Sample ({oos.get('days', 0)}d): "
                    f"CAGR={oos.get('cagr', 0) * 100:.2f}%, "
                    f"MaxDD={oos.get('max_drawdown', 0) * 100:.2f}%, "
                    f"Sharpe={oos.get('sharpe', 0):.2f}"
                )
            alloc = result.get("allocation", {})
            print(f"  Cash Reserve: {alloc.get('cash_reserve_ratio', 0) * 100:.1f}%")
            print("  Holdings:")
            for h in alloc.get("holdings", []):
                print(
                    f"    - {h['code']} ({h.get('name', '')}): "
                    f"weight={h['target_weight'] * 100:.1f}%, "
                    f"price={h.get('latest_price')}"
                )
            tickets = result.get("trade_tickets", [])
            if tickets:
                print("  Trade Tickets:")
                for t in tickets:
                    print(
                        f"    -> {t['action']} {t['code']} {t['name']}: "
                        f"{t['shares']} shares @ {t['price']:.2f} "
                        f"(Amount: {t['amount']:,.0f})"
                    )
        report_name = f"portfolio_optimize_{market}"
        _save_report(
            report_name,
            fmt,
            output_dir,
            data=result,
            metadata={"command": "portfolio", "subcommand": "optimize"},
        )
        return

    codes = [c.strip() for c in getattr(args, "codes", "").split(",") if c.strip()]
    capital = args.capital or 1000000
    market = getattr(args, "market", "A") or "A"
    output_dir, fmt = _cmd_output(args)

    print(f"Building portfolio with {len(codes)} stocks, capital={capital:,.0f}")
    regime = _safe_market_regime(market)
    print("  " + summarize_market_regime(regime))
    try:
        from data_engine import sync_portfolio_data
        from portfolio.builder import PortfolioBuilder

        # Phase 1: sync only missing data
        print(f"  Syncing {len(codes)} symbols...")
        sync_result = sync_portfolio_data(codes, market=market, history_days=365)
        print(
            f"  Sync done: {sync_result['ready']}/{sync_result['requested']} ready, "
            f"cache_hits={sync_result['cache_hits']}"
        )

        # Phase 2: all analysis reads cache only
        builder = PortfolioBuilder("My Portfolio", capital=capital)
        for c in codes:
            builder.add_from_strategy(c, market, cached_only=True)
        portfolio = builder.build(
            capital_fraction=float(regime.get("risk_budget", 1.0) or 1.0)
        )
        print(portfolio.summary())

        positions_data = []
        for p in portfolio.positions:
            positions_data.append(
                {
                    "code": p.code,
                    "name": p.name,
                    "weight": p.weight,
                    "shares": p.shares,
                    "cost": p.cost,
                }
            )
        port_data = {
            "name": portfolio.name,
            "capital": capital,
            "market": market,
            "regime": regime,
            "positions": positions_data,
            "metrics": portfolio.metrics,
        }
        md = format_portfolio_summary(
            portfolio.name,
            capital,
            positions_data,
            portfolio.metrics,
            regime=regime,
        )
        _save_report(
            f"portfolio_{market}",
            fmt,
            output_dir,
            data=port_data,
            md=md,
            metadata={"command": "portfolio", "market": market},
        )
    except Exception as exc:
        print(f"Portfolio build failed: {exc}", file=sys.stderr)
