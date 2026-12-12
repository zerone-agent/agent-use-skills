"""Alpha Momentum backtest engine with point-in-time, lagged execution.

Signals are formed at a rebalance close using data up to that close and are
executed at the NEXT trading bar, so no same-bar information leaks into fills.
Universe eligibility is evaluated per rebalance date (no as-of-today bar-count
gate) and fundamentals come only from snapshots dated on or before the signal
date. Positions are rebalanced to explicit target weights on every date,
including sells and trims of names already held.

Memory: processes data in 2-year windows (~3 years of kline per window)
instead of loading entire history at once, reducing peak memory by ~3-5x.

Args:
    capital: Initial portfolio capital.
    low_vol_min: Minimum low_vol score threshold.
    top_k: Number of stocks to select per rebalance.
    max_per_board: Maximum stocks per exchange board.
    market: Market code ("A", "HK", "US"). Defaults from config.
"""

from collections import defaultdict
from datetime import datetime
from typing import Any, Dict, List, Tuple

import numpy as np
from cache import get_cache
from config import get as cfg_get
from config import preset_factor_weights
from data_readiness import ensure_backtest_ready
from factors.growth import GrowthFactor
from factors.low_vol import LowVolFactor
from factors.momentum import MomentumFactor
from factors.quality import QualityFactor
from factors.value import ValueFactor
from utils import diversify_by_board

from portfolio.risk import RiskMetrics


class AlphaMomentumBacktest:
    """Backtest the Alpha Momentum strategy over historical data.

    Strategy weights come from the unified ``preset_factor_weights`` config
    helper. Selection is top-``top_k`` stocks, monthly rebalance, with a
    low-vol floor and an EPS>0 filter sourced from point-in-time snapshots.

    Historical name/status (e.g. ST flags) is not stored in ``stock_pool``,
    so current names are deliberately NOT applied to past dates; this is an
    acknowledged limitation rather than a source of look-ahead bias.
    """

    def __init__(
        self,
        capital: float | None = None,
        low_vol_min: float | None = None,
        top_k: int | None = None,
        max_per_board: int | None = None,
        market: str | None = None,
    ) -> None:
        self.market = (
            market
            if market is not None
            else cfg_get("alpha_momentum.default_market", "A")
        )
        self.capital = (
            capital if capital is not None else cfg_get("backtest_capital", 1_000_000)
        )
        self.low_vol_min = (
            low_vol_min if low_vol_min is not None else cfg_get("low_vol_min", 0.4)
        )
        self.top_k = top_k if top_k is not None else cfg_get("alpha_momentum.top_k", 6)
        self.max_per_board = (
            max_per_board
            if max_per_board is not None
            else cfg_get("alpha_momentum.max_per_board", 3)
        )
        self.slippage = float(cfg_get("slippage", 0.001))
        self.commission = float(cfg_get("commission", 0.0003))
        self.stamp_tax = float(cfg_get("stamp_tax", 0.001))

        self.mf = MomentumFactor()
        self.lf = LowVolFactor()
        self.qf = QualityFactor()
        self.vf = ValueFactor()
        self.gf = GrowthFactor()

    # -- Cost / config helpers ----------------------------------------------

    def _stamp_tax(self, is_etf: bool = False) -> float:
        """Return asset-class-aware sell stamp tax (ETFs are exempt in A)."""
        return 0.0 if is_etf else self.stamp_tax

    def _factor_weights(self) -> Dict[str, float]:
        """Return factor weights from the single config source of truth."""
        weights: Dict[str, float] = {}
        if preset_factor_weights is not None:
            try:
                weights = dict(preset_factor_weights("alpha_momentum") or {})
            except (KeyError, TypeError, ValueError):
                weights = {}
        if not weights:
            weights = dict(cfg_get("alpha_momentum.weights", {}) or {})
        return weights

    def _price_at(
        self,
        code: str,
        date: str,
        wsd: Dict[str, List[Dict[str, Any]]],
        price_cache: Dict[str, float],
    ) -> Tuple[float, bool]:
        """Return (price, suspended) for a code on an execution date.

        A fresh bar on ``date`` is preferred. When the code has no bar on that
        date, the last known price is carried forward and ``suspended`` is
        True; suspended names are never traded at that price.
        """
        for bar in wsd.get(code, []):
            if bar["date"] == date and float(bar["close"]) > 0:
                price = float(bar["close"])
                price_cache[code] = price
                return price, False
        cached = float(price_cache.get(code, 0.0))
        return cached, cached > 0.0

    def run(self) -> Dict[str, Any]:
        """Run the backtest simulation.

        Returns:
            Dict with CAGR, total_return, sharpe, max_drawdown, and monthly_avg.
        """
        ensure_backtest_ready(self.market)
        cache = get_cache()
        conn = cache.get_raw_connection()

        codes = self._load_eligible_codes(conn)
        all_d = self._load_dates(conn)
        _, rd = self._rebalance_dates(all_d)

        positions: Dict[str, int] = {}
        price_cache: Dict[str, float] = {}
        cash = self.capital
        nav: List[float] = []

        windows = self._build_windows(rd)
        for wstart, wend, wrd in windows:
            if not wrd:
                continue
            wsd = self._load_window_data(conn, wstart, wend)
            positions, cash, nav = self._process_window(
                wrd, wsd, codes, positions, cash, nav, conn, all_d, price_cache
            )
            wsd.clear()

        if all_d and all_d[-1] != rd[-1]:
            total = cash
            for code, shares in positions.items():
                price, _ = self._price_at(code, all_d[-1], {}, price_cache)
                total += shares * price
            nav.append(total)

        conn.close()
        return self._compute_metrics(nav, rd)

    # -- Loading helpers -----------------------------------------------------

    def _load_eligible_codes(self, conn: Any) -> List[str]:
        """Return every code with cached prices, without an as-of-today gate.

        Survivorship is avoided by including inactive/delisted codes. Per-date
        sufficiency of history is enforced in ``_score_codes`` using bars that
        exist on or before each rebalance date. Historical ST/name state is
        unavailable in ``stock_pool``, so no current-name filter is applied.
        """
        cur = conn.execute(
            "SELECT DISTINCT code FROM daily_price WHERE market=? ORDER BY code",
            (self.market,),
        )
        return [row[0] for row in cur.fetchall()]

    def _load_fundamentals_as_of(
        self, codes: List[str], as_of_date: str, conn: Any
    ) -> Dict[str, Dict[str, Any]]:
        """Load point-in-time fundamentals dated on or before ``as_of_date``.

        Snapshots dated after the signal date are never used. Codes without a
        qualifying snapshot are excluded for that date rather than being
        backfilled from a future report.

        Args:
            codes: Candidate stock codes.
            as_of_date: Maximum snapshot date (YYYY-MM-DD).
            conn: Database connection.

        Returns:
            Dict mapping code to fundamentals dict (EPS-positive only).
        """
        if not codes:
            return {}
        placeholders = ",".join(["?" for _ in codes])
        cur = conn.execute(
            f"SELECT code, date, market_cap, pe_ttm, pe_static, pb, ps_ttm, "
            f"pcf_ttm, dividend_yield, roe, roa, gross_margin, net_margin, "
            f"revenue_growth, profit_growth, debt_ratio, current_ratio, eps, bvps "
            f"FROM factor_snapshot "
            f"WHERE market=? AND code IN ({placeholders}) AND date<=? "
            f"ORDER BY code, date DESC",
            (self.market, *codes, as_of_date),
        )
        # Pick the latest qualifying snapshot per code (DESC date ordering).
        seen: set[str] = set()
        fc: Dict[str, Dict[str, Any]] = {}
        for row in cur.fetchall():
            code = row[0]
            if code in seen:
                continue
            seen.add(code)
            eps = float(row[17] or 0)
            if eps <= 0:
                continue
            fc[code] = {
                "code": code,
                "date": row[1],
                "market_cap": float(row[2] or 0),
                "pe_ttm": float(row[3] or 0),
                "pe_static": float(row[4] or 0),
                "pb": float(row[5] or 0),
                "ps_ttm": float(row[6] or 0),
                "pcf_ttm": float(row[7] or 0),
                "dividend_yield": float(row[8] or 0),
                "roe": float(row[9] or 0),
                "roa": float(row[10] or 0),
                "gross_margin": float(row[11] or 0),
                "net_margin": float(row[12] or 0),
                "revenue_growth": float(row[13] or 0),
                "profit_growth": float(row[14] or 0),
                "debt_ratio": float(row[15] or 0),
                "current_ratio": float(row[16] or 0),
                "eps": eps,
                "bvps": float(row[18] or 0),
            }
        return fc

    def _load_dates(self, conn: Any) -> List[str]:
        """Get all unique trading dates from config start_date onwards."""
        start = cfg_get("alpha_momentum.start_date", "2018-01-01")
        cur = conn.execute(
            "SELECT DISTINCT date FROM daily_price "
            "WHERE market=? AND date >= ? ORDER BY date",
            (self.market, start),
        )
        return [row[0] for row in cur.fetchall()]

    @staticmethod
    def _rebalance_dates(
        all_d: List[str],
    ) -> Tuple[Dict[str, str], List[str]]:
        """Build month-end rebalance dates from all trading dates."""
        md: Dict[str, str] = {}
        for d in all_d:
            md[d[:7]] = d
        return md, sorted(md.values())

    @staticmethod
    def _build_windows(
        rd: List[str],
    ) -> List[Tuple[str, str, List[str]]]:
        """Build 2-year processing windows with 1-year lookback overlap.

        Args:
            rd: Sorted rebalance date strings.

        Returns:
            List of (lookback_start, window_end, window_rd) tuples.
        """
        year_ranges = cfg_get(
            "alpha_momentum.window_ranges",
            [
                ("2017-01-01", "2019-12-31"),
                ("2019-01-01", "2021-12-31"),
                ("2021-01-01", "2023-12-31"),
                ("2023-01-01", "2026-12-31"),
            ],
        )
        windows = []
        for wstart, wend in year_ranges:
            w_rd = [r for r in rd if wstart[:4] <= r[:4] <= wend[:4]]
            if w_rd:
                windows.append((wstart, wend, w_rd))
        return windows

    def _load_window_data(
        self,
        conn: Any,
        start: str,
        end: str,
    ) -> Dict[str, List[Dict[str, Any]]]:
        """Load kline (code, date, close) for a date range (v2 table)."""
        cur = conn.execute(
            "SELECT d.code, d.date, d.close "
            "FROM daily_price d "
            "WHERE d.market=? AND d.date >= ? AND d.date <= ? "
            "ORDER BY d.code, d.date ASC",
            (self.market, start, end),
        )
        wsd: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        for row in cur.fetchall():
            wsd[row[0]].append({"date": row[1], "close": float(row[2])})
        return wsd

    # -- Window processing ---------------------------------------------------

    def _process_window(
        self,
        wrd: List[str],
        wsd: Dict[str, List[Dict[str, Any]]],
        all_codes: List[str],
        prev_positions: Dict[str, int],
        prev_cash: float,
        prev_nav: List[float],
        conn: Any,
        all_d: List[str],
        price_cache: Dict[str, float],
    ) -> Tuple[Dict[str, int], float, List[float]]:
        """Process rebalance dates within one window with a one-bar lag."""
        positions = dict(prev_positions)
        cash = prev_cash
        nav = list(prev_nav)
        codes = [c for c in all_codes if c in wsd]

        for i, reb_date in enumerate(wrd):
            if i == 0 and not nav:
                continue
            exec_dates = [d for d in all_d if d > reb_date]
            if not exec_dates:
                continue  # No next bar exists; nothing can be executed.
            exec_date = exec_dates[0]

            fc = self._load_fundamentals_as_of(codes, reb_date, conn)
            scored = self._score_codes(sorted(fc.keys()), wsd, fc, reb_date)
            scored.sort(key=lambda x: x[1], reverse=True)
            selected = self._select_diversified(scored)

            positions, cash = self._rebalance(
                positions, cash, selected, wsd, exec_date, price_cache
            )

            total = cash
            for code, shares in positions.items():
                price, _ = self._price_at(code, exec_date, wsd, price_cache)
                total += shares * price
            nav.append(total)

        return positions, cash, nav

    # -- Rebalance helpers ---------------------------------------------------

    def _score_codes(
        self,
        codes: List[str],
        wsd: Dict[str, List[Dict[str, Any]]],
        fc: Dict[str, Dict[str, Any]],
        reb_date: str,
    ) -> List[Tuple[str, float]]:
        """Compute composite factor scores using bars <= ``reb_date`` only."""
        min_bars = int(cfg_get("alpha_momentum.min_kline_bars", 120))
        weights = self._factor_weights()
        scored: List[Tuple[str, float]] = []
        for code in codes:
            bars = [x for x in wsd[code] if x["date"] <= reb_date]
            if len(bars) < min_bars:
                continue
            kslice = bars[::-1]  # Factors require newest-first (descending date)
            fund = fc.get(code, {})
            try:
                s = self.mf.compute(fund, kslice, self.market)
                lv = self.lf.compute(fund, kslice, self.market)
                q = self.qf.compute(fund, kslice, self.market)
                v = self.vf.compute(fund, kslice, self.market)
                g = self.gf.compute(fund, kslice, self.market)
                if lv < self.low_vol_min:
                    continue
                score = (
                    s * float(weights.get("momentum", 0.0))
                    + lv * float(weights.get("low_vol", 0.0))
                    + q * float(weights.get("quality", 0.0))
                    + v * float(weights.get("value", 0.0))
                    + g * float(weights.get("growth", 0.0))
                )
                if score > 0:
                    scored.append((code, score))
            except Exception:
                continue
        return scored

    def _rebalance(
        self,
        positions: Dict[str, int],
        cash: float,
        selected: List[str],
        wsd: Dict[str, List[Dict[str, Any]]],
        exec_date: str,
        price_cache: Dict[str, float],
    ) -> Tuple[Dict[str, int], float]:
        """Rebalance every held and selected name to equal target weights.

        Trades execute at ``exec_date`` prices (one bar after the signal).
        Names without a fresh execution bar are retained at their last known
        price and explicitly marked suspended rather than liquidated at zero.
        """
        lot = int(cfg_get("alpha_momentum.lot_size", 100))
        selected_set = set(selected)
        if not selected_set:
            target_shares = {code: 0 for code in positions}
        else:
            nav = cash
            for code, shares in positions.items():
                price, _ = self._price_at(code, exec_date, wsd, price_cache)
                nav += shares * price
            per_name = nav / len(selected_set)
            target_shares = {}
            for code in sorted(set(positions) | selected_set):
                price, suspended = self._price_at(code, exec_date, wsd, price_cache)
                if code in selected_set and price > 0 and not suspended:
                    target_shares[code] = max(0, int(per_name / price / lot) * lot)
                elif code in selected_set:
                    target_shares[code] = positions.get(code, 0)  # Suspended hold
                else:
                    target_shares[code] = 0

        for code, want in target_shares.items():
            have = positions.get(code, 0)
            delta = want - have
            if delta == 0:
                continue
            price, suspended = self._price_at(code, exec_date, wsd, price_cache)
            if price <= 0 or suspended:
                continue
            if delta > 0:
                exec_price = price * (1 + self.slippage)
                affordable = int(cash / (exec_price * (1 + self.commission)))
                shares = min(delta, affordable // lot * lot)
                if shares > 0:
                    cost = shares * exec_price * (1 + self.commission)
                    cash -= cost
                    positions[code] = have + shares
            else:
                shares = min(have, -delta)
                exec_price = price * (1 - self.slippage)
                proceeds = shares * exec_price * (
                    1 - self.commission - self._stamp_tax()
                )
                cash += proceeds
                remaining = have - shares
                if remaining > 0:
                    positions[code] = remaining
                else:
                    positions.pop(code, None)
        return positions, cash

    # -- Diversification -----------------------------------------------------

    def _select_diversified(self, scored: List[Tuple[str, float]]) -> List[str]:
        """Select top stocks with market-aware board diversification."""
        filtered = [(code, score) for code, score in scored if score > 0]
        diversified = diversify_by_board(
            [{"code": code} for code, _ in filtered],
            max_per_board=self.max_per_board,
            market=self.market,
        )
        return [item["code"] for item in diversified[: self.top_k]]

    # -- Metrics -------------------------------------------------------------

    def _compute_metrics(self, nav: List[float], rd: List[str]) -> Dict[str, Any]:
        """Compute backtest performance metrics via RiskMetrics."""
        na = np.array(nav)
        total_return = (na[-1] - na[0]) / na[0]
        start_dt = datetime.strptime(rd[0], "%Y-%m-%d")
        end_dt = datetime.strptime(rd[-1], "%Y-%m-%d")
        years = max((end_dt - start_dt).days / 365.25, 0.1)
        cagr = (na[-1] / na[0]) ** (1 / years) - 1

        period_returns: List[float] = []
        for k in range(1, len(na)):
            if na[k - 1] > 0:
                period_returns.append((na[k] - na[k - 1]) / na[k - 1])

        ret_arr = np.array(period_returns)
        sharpe = 0.0
        if len(ret_arr) > 1 and np.std(ret_arr) > 0:
            sharpe = float(np.mean(ret_arr) / np.std(ret_arr) * np.sqrt(12))

        risk = RiskMetrics(period_returns, frequency=12)  # monthly returns

        return {
            "pool_size": len(rd) - 1,
            "period_start": rd[0],
            "period_end": rd[-1],
            "years": round(years, 1),
            "cagr": round(cagr, 4),
            "total_return": round(total_return, 4),
            "sharpe": round(sharpe, 2),
            "max_drawdown": round(risk.max_drawdown(), 4),
            "monthly_avg": round(float(np.mean(ret_arr)) * 100, 2),
        }
