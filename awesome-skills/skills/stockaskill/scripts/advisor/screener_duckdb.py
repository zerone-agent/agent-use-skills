"""Vectorized cross-sectional stock screener powered by DuckDB OLAP engine.

Provides sub-second multi-factor screening across millions of historical
price rows for A, HK, and US equities.
"""

from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

from cache import get_cache
from config import get as cfg_get
from config import preset_factor_weights

_FACTOR_COLUMNS = {
    "momentum": "momentum_score",
    "low_vol": "low_vol_score",
    "quality": "quality_score",
    "value": "value_score",
    "growth": "growth_score",
}
_PRESET_ALIASES = {
    "low_volatility": "low_vol",
    "value": "deep_value",
    "balanced": "momentum_enhanced",
}
_BAD_QUALITY_FLAGS = ("zero_vol", "limit_up", "limit_down", "data_err")


def _normalize_preset(preset: str) -> str:
    """Map a user-facing preset alias to its canonical config key."""
    return _PRESET_ALIASES.get(preset, preset)


def _score_expression(preset: str) -> str:
    """Build a SQL score expression from the single config weight source."""
    weights = preset_factor_weights(_normalize_preset(preset))
    terms = [
        f"({float(weight):.6f} * COALESCE(fds.{_FACTOR_COLUMNS[name]}, 0))"
        for name, weight in weights.items()
        if weight and name in _FACTOR_COLUMNS
    ]
    return "(" + " + ".join(terms) + ")" if terms else "0.0"


def _quality_filter(alias: str) -> str:
    """Return SQL rejecting suspended, limit-locked or malformed latest bars."""
    return " AND ".join(
        f"COALESCE({alias}.quality_flags, '') NOT LIKE '%{flag}%'"
        for flag in _BAD_QUALITY_FLAGS
    )


class DuckDBScreener:
    """Sub-second cross-sectional screener operating directly on DuckDB."""

    def __init__(self) -> None:
        self.cache = get_cache()
        self.engine: Any = getattr(self.cache, "engine", None)

    def _get_latest_market_date(self, market: str) -> Optional[str]:
        """Return latest cached trading date for a market, or None."""
        try:
            if hasattr(self.engine, "fetchall"):
                rows = self.engine.fetchall(
                    "SELECT MAX(date) AS max_date FROM daily_price WHERE market = ?",
                    (market,),
                )
                if rows and isinstance(rows, list) and isinstance(rows[0], dict):
                    latest = rows[0].get("max_date")
                    if isinstance(latest, str) and latest:
                        return str(latest)[:10]
        except Exception:
            pass
        return None

    def _get_min_active_date(self, market: str, max_stale_days: int = 10) -> str:
        """Return minimum latest_date for a symbol to be considered actively trading."""
        latest = self._get_latest_market_date(market)
        if latest:
            base_dt = datetime.strptime(latest, "%Y-%m-%d")
            return (base_dt - timedelta(days=max_stale_days)).strftime("%Y-%m-%d")
        return (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")

    def get_universe_readiness(
        self, market: str = "A", min_symbols: int = 50
    ) -> Dict[str, Any]:
        """Inspect local DuckDB readiness for cross-sectional screening."""
        cached_symbols = 0
        latest_date = ""
        snapshot_date = ""
        try:
            if hasattr(self.engine, "fetchall"):
                rows = self.engine.fetchall(
                    "SELECT COUNT(DISTINCT code) AS cnt, MAX(date) AS max_date "
                    "FROM daily_price WHERE market = ?",
                    (market,),
                )
                if rows and isinstance(rows, list) and isinstance(rows[0], dict):
                    cnt_val = rows[0].get("cnt", 0)
                    if isinstance(cnt_val, (int, float)):
                        cached_symbols = int(cnt_val)
                    max_d = rows[0].get("max_date")
                    if isinstance(max_d, str):
                        latest_date = str(max_d)[:10]
                srows = self.engine.fetchall(
                    "SELECT MAX(trade_date) AS max_snap FROM factor_daily_snapshot "
                    "WHERE market = ?",
                    (market,),
                )
                if srows and isinstance(srows, list) and isinstance(srows[0], dict):
                    max_snap = srows[0].get("max_snap")
                    if isinstance(max_snap, str):
                        snapshot_date = str(max_snap)[:10]
        except Exception:
            pass
        return {
            "market": market,
            "cached_symbols": cached_symbols,
            "latest_date": latest_date,
            "snapshot_date": snapshot_date,
            "is_ready": cached_symbols >= min_symbols,
        }

    def _get_cutoff_date(self, market: str, lookback_days: int) -> str:
        """Compute lookback cutoff date relative to latest available price date."""
        latest = self._get_latest_market_date(market)
        if latest:
            base_dt = datetime.strptime(latest, "%Y-%m-%d")
            return (base_dt - timedelta(days=lookback_days)).strftime("%Y-%m-%d")
        return (datetime.now() - timedelta(days=lookback_days)).strftime("%Y-%m-%d")

    def screen(
        self,
        market: str = "A",
        preset: str = "momentum_enhanced",
        top_n: int = 10,
        min_mcap: float = 0,
        sector: Optional[str] = None,
        lookback_days: int = 365,
    ) -> List[Dict[str, Any]]:
        """Screen and rank universe based on quantitative presets.

        Args:
            market: Target market (A, HK, US).
            preset: Strategy preset (momentum_enhanced, low_vol, deep_value,
                balanced).
            top_n: Number of candidate stocks to return.
            min_mcap: Minimum market cap filter in亿元.
            sector: Optional industry sector filter.
            lookback_days: Days of recent history to evaluate.

        Returns:
            List of ranked candidate dicts with score and metrics.
        """
        preset = _normalize_preset(preset)

        if self.engine is None:
            from advisor.scanner import MarketScanner

            return MarketScanner().scan_top(
                market=market, top_n=top_n, sector=sector, min_mcap=min_mcap
            )

        snapshot_results = self._try_screen_from_snapshot(
            market=market,
            preset=preset,
            top_n=top_n,
            min_mcap=min_mcap,
            sector=sector,
        )
        if snapshot_results is not None:
            return snapshot_results

        if preset in ("low_vol", "low_volatility"):
            return self._screen_low_vol(
                market=market,
                top_n=top_n,
                min_mcap=min_mcap,
                sector=sector,
                lookback_days=lookback_days,
            )
        elif preset in ("deep_value", "value"):
            return self._screen_value(
                market=market,
                top_n=top_n,
                min_mcap=min_mcap,
                sector=sector,
                lookback_days=lookback_days,
            )
        else:
            return self._screen_momentum(
                market=market,
                top_n=top_n,
                min_mcap=min_mcap,
                sector=sector,
                lookback_days=lookback_days,
            )

    def _try_screen_from_snapshot(
        self,
        market: str,
        preset: str,
        top_n: int,
        min_mcap: float,
        sector: Optional[str],
    ) -> Optional[List[Dict[str, Any]]]:
        """Use precomputed factor_daily_snapshot when fresh and populated."""
        try:
            if not hasattr(self.engine, "fetchall"):
                return None
            latest_price_date = self._get_latest_market_date(market)
            snap_rows = self.engine.fetchall(
                "SELECT MAX(trade_date) AS max_snap FROM factor_daily_snapshot "
                "WHERE market = ?",
                (market,),
            )
            if (
                not snap_rows
                or not isinstance(snap_rows[0], dict)
                or not isinstance(snap_rows[0].get("max_snap"), str)
            ):
                return None
            snap_date = str(snap_rows[0]["max_snap"])[:10]
            if not latest_price_date or snap_date < self._get_min_active_date(
                market, max_stale_days=3
            ):
                return None
            cnt_rows = self.engine.fetchall(
                "SELECT COUNT(*) AS cnt FROM factor_daily_snapshot "
                "WHERE market = ? AND trade_date = ? AND is_active = 1 AND is_st = 0",
                (market, snap_date),
            )
            cnt_val = (
                cnt_rows[0].get("cnt", 0)
                if cnt_rows and isinstance(cnt_rows[0], dict)
                else 0
            )
            if not isinstance(cnt_val, (int, float)) or cnt_val < 50:
                return None

            score_expr = _score_expression(preset)
            min_amount = float(cfg_get("min_avg_amount_20d", 20000000))
            liquidity_filter = (
                f"AND liq.avg_amount_20d >= {min_amount:.2f} "
                f"AND {_quality_filter('liq')}"
            )

            sector_filter = "AND fds.sector = ?" if sector else ""
            mcap_filter = "AND fds.market_cap >= ?" if min_mcap > 0 else ""
            params: List[Any] = [market, market, snap_date]
            if sector:
                params.append(sector)
            if min_mcap > 0:
                params.append(min_mcap)
            params.append(top_n)

            sql = f"""
            SELECT
                fds.code,
                COALESCE(NULLIF(fds.name, ''), fds.code) AS name,
                COALESCE(fds.sector, '') AS sector,
                COALESCE(fds.industry, '') AS industry,
                COALESCE(fds.market_cap, 0) AS market_cap,
                fds.trade_date AS latest_date,
                COALESCE(dp.close, 0) AS current_price,
                fds.ret_6m,
                fds.vol_12m,
                fds.pe_ttm,
                fds.pb,
                fds.roe,
                fds.f_score,
                {score_expr} AS score
            FROM factor_daily_snapshot fds
            LEFT JOIN daily_price dp
                ON fds.code = dp.code
                AND fds.market = dp.market
                AND fds.trade_date = dp.date
            LEFT JOIN (
                SELECT
                    code,
                    market,
                    date,
                    quality_flags,
                    AVG(amount) OVER (
                        PARTITION BY code ORDER BY date
                        ROWS BETWEEN 19 PRECEDING AND CURRENT ROW
                    ) AS avg_amount_20d,
                    ROW_NUMBER() OVER (
                        PARTITION BY code ORDER BY date DESC
                    ) AS rn
                FROM daily_price
                WHERE market = ?
            ) liq
                ON liq.code = fds.code
                AND liq.market = fds.market
                AND liq.rn = 1
            WHERE fds.market = ?
              AND fds.trade_date = ?
              AND fds.is_active = 1
              AND fds.is_st = 0
              AND fds.is_new_listing = 0
              AND COALESCE(dp.close, 0) > 2.0
              {liquidity_filter}
              {sector_filter}
              {mcap_filter}
            ORDER BY score DESC
            LIMIT ?
            """
            raw = self.engine.fetchall(sql, tuple(params))
            if not raw:
                return None
            results = []
            for r in raw:
                results.append(
                    {
                        "code": r["code"],
                        "name": r.get("name", r["code"]),
                        "sector": r.get("sector", ""),
                        "industry": r.get("industry", ""),
                        "market": market,
                        "latest_date": r.get("latest_date", ""),
                        "current_price": round(
                            float(r.get("current_price", 0) or 0), 2
                        ),
                        "score": round(float(r.get("score", 0) or 0), 2),
                        "source": "factor_daily_snapshot",
                        "metrics": {
                            "ret_6m": round(float(r.get("ret_6m", 0) or 0) * 100, 2),
                            "vol_12m": round(float(r.get("vol_12m", 0) or 0) * 100, 2),
                            "pe_ttm": round(float(r.get("pe_ttm", 0) or 0), 2),
                            "pb": round(float(r.get("pb", 0) or 0), 2),
                            "f_score": int(r.get("f_score", 0) or 0),
                            "market_cap": round(float(r.get("market_cap", 0) or 0), 2),
                        },
                    }
                )
            return results
        except Exception:
            return None

    def _screen_momentum(
        self,
        market: str,
        top_n: int,
        min_mcap: float,
        sector: Optional[str],
        lookback_days: int = 365,
    ) -> List[Dict[str, Any]]:
        """Screen for risk-adjusted skip-1M momentum leaders."""
        sector_filter = "AND sp.sector = ?" if sector else ""
        mcap_filter = "AND sp.total_market_cap >= ?" if min_mcap > 0 else ""
        min_amount = float(cfg_get("min_avg_amount_20d", 20000000))
        min_days = int(cfg_get("min_trade_days_20d", 15))

        cutoff = self._get_cutoff_date(market, max(lookback_days + 180, 540))
        min_active_date = self._get_min_active_date(market)
        params: List[Any] = [market, cutoff, min_active_date]
        if sector:
            params.append(sector)
        if min_mcap > 0:
            params.append(min_mcap)
        params.append(top_n)

        sql = f"""
        WITH windowed AS (
            SELECT
                dp.code,
                dp.market,
                dp.date,
                dp.close,
                dp.amount,
                LAG(dp.close, 20) OVER (
                    PARTITION BY dp.code ORDER BY dp.date
                ) as close_20d,
                LAG(dp.close, 60) OVER (
                    PARTITION BY dp.code ORDER BY dp.date
                ) as close_60d,
                LAG(dp.close, 120) OVER (
                    PARTITION BY dp.code ORDER BY dp.date
                ) as close_120d,
                AVG(dp.amount) OVER (
                    PARTITION BY dp.code ORDER BY dp.date
                    ROWS BETWEEN 19 PRECEDING AND CURRENT ROW
                ) as avg_amount_20d,
                COUNT(CASE WHEN dp.amount > 0 THEN 1 END) OVER (
                    PARTITION BY dp.code ORDER BY dp.date
                    ROWS BETWEEN 19 PRECEDING AND CURRENT ROW
                ) as trade_days_20d,
                dp.quality_flags,
                ROW_NUMBER() OVER (
                    PARTITION BY dp.code ORDER BY dp.date DESC
                ) as rn
            FROM daily_price dp
            WHERE dp.market = ? AND dp.date >= ?
        ),
        latest_ranks AS (
            SELECT
                w.code,
                w.market,
                w.date as latest_date,
                w.close as current_price,
                w.close_20d,
                w.close_60d,
                w.close_120d,
                w.avg_amount_20d,
                w.trade_days_20d,
                w.quality_flags,
                (w.close - w.close_20d) / NULLIF(w.close_20d, 0) as ret_20d,
                (w.close - w.close_60d) / NULLIF(w.close_60d, 0) as ret_60d,
                (w.close - w.close_120d) / NULLIF(w.close_120d, 0) as ret_120d,
                (w.close_20d - w.close_120d)
                    / NULLIF(w.close_120d, 0) as ret_120d_ex_20d
            FROM windowed w
            WHERE w.rn = 1 AND w.close > 0 AND w.close_60d > 0
        )
        SELECT
            lr.code,
            COALESCE(sp.name, lr.code) as name,
            COALESCE(sp.sector, '') as sector,
            COALESCE(sp.industry, '') as industry,
            COALESCE(sp.total_market_cap, 0) as market_cap,
            lr.latest_date,
            lr.current_price,
            lr.ret_20d,
            lr.ret_60d,
            lr.ret_120d,
            (
                COALESCE(lr.ret_120d_ex_20d, lr.ret_60d, 0) * 0.55
                + COALESCE(lr.ret_60d, 0) * 0.45
            ) as score
        FROM latest_ranks lr
        LEFT JOIN stock_pool sp ON lr.code = sp.code AND lr.market = sp.market
        WHERE lr.current_price > 2.0
          AND lr.latest_date >= ?
          AND lr.current_price > lr.close_60d
          AND (sp.is_active IS NULL OR sp.is_active = 1)
          AND COALESCE(sp.name, '') NOT LIKE '%ST%'
          AND COALESCE(sp.name, '') NOT LIKE '%退%'
          AND lr.avg_amount_20d >= {min_amount:.2f}
          AND lr.trade_days_20d >= {min_days}
          AND {_quality_filter('lr')}
          {sector_filter}
          {mcap_filter}
        ORDER BY score DESC
        LIMIT ?
        """
        raw = self.engine.fetchall(sql, tuple(params))
        results = []
        for r in raw:
            results.append(
                {
                    "code": r["code"],
                    "name": r.get("name", r["code"]),
                    "sector": r.get("sector", ""),
                    "industry": r.get("industry", ""),
                    "market": market,
                    "latest_date": r.get("latest_date", ""),
                    "current_price": round(float(r.get("current_price", 0)), 2),
                    "score": round(float(r.get("score", 0)) * 100, 2),
                    "source": "screener_momentum_fallback",
                    "metrics": {
                        "ret_20d": round(float(r.get("ret_20d", 0) or 0) * 100, 2),
                        "ret_60d": round(float(r.get("ret_60d", 0) or 0) * 100, 2),
                        "ret_120d": round(float(r.get("ret_120d", 0) or 0) * 100, 2),
                        "market_cap": round(float(r.get("market_cap", 0) or 0), 2),
                    },
                }
            )
        return results

    def _screen_low_vol(
        self,
        market: str,
        top_n: int,
        min_mcap: float,
        sector: Optional[str],
        lookback_days: int = 365,
    ) -> List[Dict[str, Any]]:
        """Screen for low-volatility defensive stocks."""
        sector_filter = "AND sp.sector = ?" if sector else ""
        mcap_filter = "AND sp.total_market_cap >= ?" if min_mcap > 0 else ""
        min_amount = float(cfg_get("min_avg_amount_20d", 20000000))
        min_days = int(cfg_get("min_trade_days_20d", 15))

        cutoff = self._get_cutoff_date(market, max(lookback_days, 365))
        min_active_date = self._get_min_active_date(market)
        params: List[Any] = [market, cutoff, min_active_date]
        if sector:
            params.append(sector)
        if min_mcap > 0:
            params.append(min_mcap)
        params.append(top_n)

        sql = f"""
        WITH recent_prices AS (
            SELECT
                code,
                market,
                date,
                close,
                amount,
                quality_flags,
                (close - LAG(close) OVER (PARTITION BY code ORDER BY date))
                    / NULLIF(LAG(close) OVER (PARTITION BY code ORDER BY date), 0)
                    as daily_ret,
                ROW_NUMBER() OVER (
                    PARTITION BY code ORDER BY date DESC
                ) as rn
            FROM daily_price
            WHERE market = ? AND date >= ?
        ),
        vol_calc AS (
            SELECT
                code,
                market,
                MAX(date) as latest_date,
                ARGMAX(close, date) as current_price,
                ARGMAX(quality_flags, date) as quality_flags,
                STDDEV_POP(daily_ret) * SQRT(252) as ann_vol,
                AVG(CASE WHEN rn <= 20 THEN amount ELSE NULL END) as avg_amount_20d,
                COUNT(CASE WHEN rn <= 20 AND amount > 0 THEN 1 END)
                    as trade_days_20d,
                COUNT(daily_ret) as trade_days
            FROM recent_prices
            WHERE rn <= 60
            GROUP BY code, market
            HAVING COUNT(daily_ret) >= 30 AND STDDEV_POP(daily_ret) > 0
        )
        SELECT
            vc.code,
            COALESCE(sp.name, vc.code) as name,
            COALESCE(sp.sector, '') as sector,
            COALESCE(sp.industry, '') as industry,
            COALESCE(sp.total_market_cap, 0) as market_cap,
            vc.latest_date,
            vc.current_price,
            vc.ann_vol,
            (1.0 / NULLIF(vc.ann_vol, 0)) as score
        FROM vol_calc vc
        LEFT JOIN stock_pool sp ON vc.code = sp.code AND vc.market = sp.market
        WHERE vc.current_price > 2.0
          AND vc.latest_date >= ?
          AND (sp.is_active IS NULL OR sp.is_active = 1)
          AND COALESCE(sp.name, '') NOT LIKE '%ST%'
          AND COALESCE(sp.name, '') NOT LIKE '%退%'
          AND vc.avg_amount_20d >= {min_amount:.2f}
          AND vc.trade_days_20d >= {min_days}
          AND {_quality_filter('vc')}
          {sector_filter}
          {mcap_filter}
        ORDER BY vc.ann_vol ASC
        LIMIT ?
        """
        raw = self.engine.fetchall(sql, tuple(params))
        results = []
        for r in raw:
            ann_vol = float(r.get("ann_vol", 0) or 0)
            results.append(
                {
                    "code": r["code"],
                    "name": r.get("name", r["code"]),
                    "sector": r.get("sector", ""),
                    "industry": r.get("industry", ""),
                    "market": market,
                    "latest_date": r.get("latest_date", ""),
                    "current_price": round(float(r.get("current_price", 0)), 2),
                    "score": round(max(0, (0.50 - ann_vol)) * 200, 2),
                    "source": "screener_low_vol_fallback",
                    "metrics": {
                        "annualized_vol": round(ann_vol * 100, 2),
                        "market_cap": round(float(r.get("market_cap", 0) or 0), 2),
                    },
                }
            )
        return results

    def _screen_value(
        self,
        market: str,
        top_n: int,
        min_mcap: float,
        sector: Optional[str],
        lookback_days: int = 365,
    ) -> List[Dict[str, Any]]:
        """Screen for high quality value stocks with reasonable PE/PB."""
        sector_filter = "AND sp.sector = ?" if sector else ""
        mcap_filter = "AND sp.total_market_cap >= ?" if min_mcap > 0 else ""
        min_amount = float(cfg_get("min_avg_amount_20d", 20000000))
        min_days = int(cfg_get("min_trade_days_20d", 15))

        cutoff = self._get_cutoff_date(market, max(lookback_days, 180))
        min_active_date = self._get_min_active_date(market)
        params: List[Any] = [market, cutoff, market, min_active_date]
        if sector:
            params.append(sector)
        if min_mcap > 0:
            params.append(min_mcap)
        params.append(top_n)

        sql = f"""
        WITH latest_p AS (
            SELECT
                code,
                market,
                date as latest_date,
                close as current_price,
                quality_flags,
                AVG(amount) OVER (
                    PARTITION BY code ORDER BY date
                    ROWS BETWEEN 19 PRECEDING AND CURRENT ROW
                ) as avg_amount_20d,
                COUNT(CASE WHEN amount > 0 THEN 1 END) OVER (
                    PARTITION BY code ORDER BY date
                    ROWS BETWEEN 19 PRECEDING AND CURRENT ROW
                ) as trade_days_20d,
                ROW_NUMBER() OVER (
                    PARTITION BY code ORDER BY date DESC
                ) as rn
            FROM daily_price
            WHERE market = ? AND date >= ?
        ),
        latest_f AS (
            SELECT
                code,
                market,
                pe_ttm,
                pb,
                CASE
                    WHEN ABS(COALESCE(roe, 0)) <= 1.5 THEN COALESCE(roe, 0) * 100.0
                    ELSE COALESCE(roe, 0)
                END as roe_pct,
                dividend_yield,
                ROW_NUMBER() OVER (
                    PARTITION BY code ORDER BY date DESC
                ) as rn
            FROM factor_snapshot
            WHERE market = ?
        )
        SELECT
            lp.code,
            COALESCE(sp.name, lp.code) as name,
            COALESCE(sp.sector, '') as sector,
            COALESCE(sp.industry, '') as industry,
            COALESCE(sp.total_market_cap, 0) as market_cap,
            lp.latest_date,
            lp.current_price,
            COALESCE(lf.pe_ttm, 0) as pe_ttm,
            COALESCE(lf.pb, 0) as pb,
            COALESCE(lf.roe_pct, 0) as roe,
            COALESCE(lf.dividend_yield, 0) as dividend_yield,
            (
                (100.0 / NULLIF(lf.pe_ttm, 0))
                + 0.5 * COALESCE(lf.roe_pct, 0)
                - 2.0 * COALESCE(lf.pb, 0)
            ) as score
        FROM latest_p lp
        LEFT JOIN latest_f lf
            ON lp.code = lf.code AND lp.market = lf.market AND lf.rn = 1
        LEFT JOIN stock_pool sp ON lp.code = sp.code AND lp.market = sp.market
        WHERE lp.rn = 1
          AND lp.current_price > 2.0
          AND lp.latest_date >= ?
          AND (sp.is_active IS NULL OR sp.is_active = 1)
          AND COALESCE(sp.name, '') NOT LIKE '%ST%'
          AND COALESCE(sp.name, '') NOT LIKE '%退%'
          AND lp.avg_amount_20d >= {min_amount:.2f}
          AND lp.trade_days_20d >= {min_days}
          AND {_quality_filter('lp')}
          AND lf.pe_ttm > 0 AND lf.pe_ttm < 40
          AND lf.pb > 0 AND lf.pb < 5
          AND lf.roe_pct > 5
          {sector_filter}
          {mcap_filter}
        ORDER BY score DESC
        LIMIT ?
        """
        raw = self.engine.fetchall(sql, tuple(params))
        results = []
        for r in raw:
            results.append(
                {
                    "code": r["code"],
                    "name": r.get("name", r["code"]),
                    "sector": r.get("sector", ""),
                    "industry": r.get("industry", ""),
                    "market": market,
                    "latest_date": r.get("latest_date", ""),
                    "current_price": round(float(r.get("current_price", 0)), 2),
                    "score": round(float(r.get("score", 0)), 2),
                    "source": "screener_value_fallback",
                    "metrics": {
                        "pe_ttm": round(float(r.get("pe_ttm", 0)), 2),
                        "pb": round(float(r.get("pb", 0)), 2),
                        "roe": round(float(r.get("roe", 0) or 0), 2),
                        "dividend_yield": round(
                            float(r.get("dividend_yield", 0)) * 100, 2
                        ),
                    },
                }
            )
        return results
