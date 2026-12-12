"""Daily backtesting engine: date-stamped signals with lagged execution."""

from typing import Any, Dict, List

import numpy as np
from config import get as cfg_get
from data_engine import get_kline
from data_readiness import ensure_symbols_ready

from portfolio.risk import RiskMetrics


class BacktestEngine:
    """Daily backtesting engine with explicit exposure and one-bar lag.

    Signals must carry a ``date`` (YYYY-MM-DD). A signal dated ``t`` is
    executed at the next trading bar ``t+1`` using that bar's close, so a
    signal is never filled with the same bar that produced it. A signal with
    no date is anchored to the first common date and therefore also fills at
    the following bar. Exposure is a TOTAL fraction of portfolio value split
    across the active signals on that date.
    """

    def __init__(
        self,
        capital: float | None = None,
        commission: float | None = None,
        stamp_tax: float | None = None,
        slippage: float | None = None,
        exposure_fraction: float | None = None,
    ) -> None:
        self.initial_capital = (
            capital if capital is not None else float(cfg_get("backtest_capital", 1e6))
        )
        self.capital = self.initial_capital
        self.commission = (
            commission
            if commission is not None
            else float(cfg_get("commission", 0.0003))
        )
        self.stamp_tax = (
            stamp_tax if stamp_tax is not None else float(cfg_get("stamp_tax", 0.001))
        )
        self.slippage = (
            slippage if slippage is not None else float(cfg_get("slippage", 0.001))
        )
        self.exposure_fraction = (
            exposure_fraction
            if exposure_fraction is not None
            else float(cfg_get("backtest.exposure_fraction", 0.10))
        )
        self.positions: Dict[str, int] = {}
        self.nav_history: List[float] = [self.initial_capital]
        self.trade_log: List[Dict[str, Any]] = []

    def _stamp_tax_for(self, market: str) -> float:
        """Return sell stamp tax; ETF/fund trades are exempt."""
        return 0.0 if market == "FUND" else self.stamp_tax

    def run(
        self,
        signals: List[Dict[str, Any]],
        start_date: str = "",
        end_date: str = "",
    ) -> Dict[str, Any]:
        """Run backtest on a list of date-stamped stock signals.

        Args:
            signals: Dicts with 'code', 'market', 'signal', 'score', and
                preferably 'date' (YYYY-MM-DD).
            start_date: Optional inclusive backtest start date.
            end_date: Optional inclusive backtest end date.

        Returns:
            Dict with nav_history, returns, risk_metrics, trades.
        """
        codes_by_market: Dict[str, List[str]] = {}
        for sig in signals:
            code = str(sig.get("code", ""))
            market = str(sig.get("market", "A") or "A")
            if code:
                codes_by_market.setdefault(market, []).append(code)
        for market, codes in codes_by_market.items():
            ensure_symbols_ready(
                codes,
                market=market,
                history_days=250,
                need_fundamentals=False,
            )

        all_kline: Dict[str, List[Dict[str, Any]]] = {}
        market_by_code: Dict[str, str] = {}
        for sig in signals:
            code = str(sig.get("code", ""))
            market = str(sig.get("market", "A") or "A")
            if not code:
                continue
            kline = get_kline(code, market, days=250)
            if kline:
                all_kline[code] = kline
                market_by_code[code] = market

        if not all_kline:
            return {"error": "No K-line data available"}

        dates = self._get_common_dates(all_kline)
        if start_date:
            dates = [d for d in dates if d >= start_date]
        if end_date:
            dates = [d for d in dates if d <= end_date]
        if not dates:
            return {"error": "No common dates"}

        signals_by_date: Dict[str, List[Dict[str, Any]]] = {}
        for sig in signals:
            code = str(sig.get("code", ""))
            if code not in all_kline:
                continue
            sig_date = str(sig.get("date", "") or dates[0])
            signals_by_date.setdefault(sig_date, []).append(sig)

        for i, date in enumerate(dates):
            if i == 0:
                continue  # No prior bar exists to form a lagged signal.
            signal_date = dates[i - 1]
            self._step(
                date,
                signals_by_date.get(signal_date, []),
                all_kline,
                market_by_code,
            )

        returns = np.diff(self.nav_history) / self.nav_history[:-1]
        risk = RiskMetrics(returns.tolist())

        return {
            "initial_capital": self.initial_capital,
            "final_capital": self.nav_history[-1],
            "total_return": (self.nav_history[-1] - self.initial_capital)
            / self.initial_capital,
            "nav_history": self.nav_history,
            "risk_metrics": risk.summary(),
            "trades": self.trade_log,
            "num_trades": len(self.trade_log),
            "exposure_fraction": self.exposure_fraction,
            "execution_lag_bars": 1,
        }

    def _get_common_dates(
        self, all_kline: Dict[str, List[Dict[str, Any]]]
    ) -> List[str]:
        """Get ascending common trading dates across all stocks."""
        date_sets = []
        for kline in all_kline.values():
            dates = set(r.get("date", "") for r in kline)
            dates.discard("")
            date_sets.append(dates)
        if not date_sets:
            return []
        common = date_sets[0]
        for ds in date_sets[1:]:
            common = common & ds
        return sorted(common)

    def _step(
        self,
        date: str,
        active_signals: List[Dict[str, Any]],
        all_kline: Dict[str, List[Dict[str, Any]]],
        market_by_code: Dict[str, str],
    ) -> None:
        """Execute lagged signals at ``date`` close and record NAV."""
        close_by_code: Dict[str, float] = {}
        for code, kline in all_kline.items():
            day_data = next((r for r in kline if r.get("date") == date), None)
            if day_data and float(day_data.get("close", 0)) > 0:
                close_by_code[code] = float(day_data["close"])

        portfolio_value = self.capital + sum(
            shares * close_by_code[code]
            for code, shares in self.positions.items()
            if code in close_by_code
        )

        for sig in active_signals:
            code = str(sig.get("code", ""))
            price = close_by_code.get(code, 0.0)
            if price <= 0:
                continue
            action = sig.get("signal")
            if action == "SELL" and code in self.positions:
                sell_price = price * (1 - self.slippage)
                shares = self.positions.pop(code)
                market = market_by_code.get(code, "A")
                revenue = shares * sell_price * (
                    1 - self.commission - self._stamp_tax_for(market)
                )
                self.capital += revenue
                self.trade_log.append(
                    {
                        "date": date,
                        "code": code,
                        "action": "SELL",
                        "shares": shares,
                        "price": sell_price,
                    }
                )
            elif action == "BUY" and code not in self.positions:
                buy_price = price * (1 + self.slippage)
                # Total exposure is split across the active signals on this
                # date, not applied in full to each signal.
                alloc = portfolio_value * self.exposure_fraction / max(
                    len(active_signals), 1
                )
                shares = int(alloc / buy_price / 100) * 100
                if shares > 0:
                    cost = shares * buy_price * (1 + self.commission)
                    if cost <= self.capital:
                        self.positions[code] = shares
                        self.capital -= cost
                        self.trade_log.append(
                            {
                                "date": date,
                                "code": code,
                                "action": "BUY",
                                "shares": shares,
                                "price": buy_price,
                            }
                        )

        total = self.capital + sum(
            shares * close_by_code[code]
            for code, shares in self.positions.items()
            if code in close_by_code
        )
        self.nav_history.append(total)
