"""Portfolio rebalancing strategies."""

from datetime import datetime
from typing import Any, Dict, List

from config import get as cfg_get
from models import Portfolio


class Rebalancer:
    """Portfolio rebalancing engine."""

    def __init__(
        self,
        method: str = "calendar",
        threshold: float = 0.05,
        calendar: str = "monthly",
    ) -> None:
        self.method = method  # 'calendar', 'threshold', 'hybrid'
        self.threshold = threshold  # 5% deviation
        self.calendar = calendar  # 'weekly', 'monthly', 'quarterly'

    def should_rebalance(
        self,
        portfolio: Portfolio,
        last_rebalance: str = "",
        target_weights: Dict[str, float] | None = None,
    ) -> bool:
        """Check if portfolio needs rebalancing.

        Args:
            portfolio: Current portfolio state.
            last_rebalance: Date of last rebalance (YYYY-MM-DD).
            target_weights: Target weights by stock code (used for threshold method).

        Returns:
            True if rebalancing is needed.
        """
        if self.method == "calendar":
            return self._calendar_check(last_rebalance)
        if self.method == "threshold":
            return self._threshold_check(portfolio, target_weights)
        if self.method == "hybrid":
            return self._calendar_check(last_rebalance) or self._threshold_check(
                portfolio, target_weights
            )
        return False

    def _calendar_check(self, last_rebalance: str) -> bool:
        if not last_rebalance:
            return True
        try:
            last = datetime.strptime(last_rebalance, "%Y-%m-%d")
            now = datetime.now()
            diff = (now - last).days

            if self.calendar == "weekly":
                return diff >= 7
            if self.calendar == "monthly":
                return diff >= 30
            if self.calendar == "quarterly":
                return diff >= 90
        except (ValueError, TypeError):
            return True
        return False

    def _threshold_check(
        self,
        portfolio: Portfolio,
        target_weights: Dict[str, float] | None = None,
    ) -> bool:
        if not portfolio.positions:
            return False
        total_value = sum(
            p.shares * p.current_price for p in portfolio.positions
        )
        equal_weight = 1.0 / len(portfolio.positions)
        if total_value <= 0:
            for pos in portfolio.positions:
                expected = (
                    target_weights.get(pos.code, equal_weight)
                    if target_weights
                    else equal_weight
                )
                deviation = abs(pos.weight - expected)
                if deviation > self.threshold:
                    return True
            return False
        for pos in portfolio.positions:
            expected = (
                target_weights.get(pos.code, equal_weight)
                if target_weights
                else equal_weight
            )
            current_weight = (pos.shares * pos.current_price) / total_value
            deviation = abs(current_weight - expected)
            if deviation > self.threshold:
                return True
        return False

    def rebalance(
        self,
        portfolio: Portfolio,
        new_weights: Dict[str, float],
        prices: Dict[str, float] | None = None,
    ) -> List[Dict[str, Any]]:
        """Generate rebalancing trades for held and newly targeted names.

        The candidate set is the union of current positions and target codes,
        so new names can be added (with prices supplied via ``prices``) and
        removed names are sold down to zero.

        Args:
            portfolio: Current portfolio.
            new_weights: Target weights by stock code (0 means exit).
            prices: Optional price map; required for codes not yet held.

        Returns:
            List of trade instructions.
        """
        trades: List[Dict[str, Any]] = []
        price_map = dict(prices or {})
        holdings = {p.code: p for p in portfolio.positions}
        for p in portfolio.positions:
            price_map.setdefault(p.code, p.current_price)

        total_value = sum(
            p.shares * price_map.get(p.code, p.current_price)
            for p in portfolio.positions
        )
        if total_value <= 0:
            return trades

        lot_size = int(cfg_get("alpha_momentum.lot_size", 100))
        min_trade_fraction = float(cfg_get("rebalance.min_trade_fraction", 0.01))
        for code in sorted(set(holdings) | set(new_weights)):
            price = float(price_map.get(code, 0.0))
            if price <= 0:
                continue
            target = float(new_weights.get(code, 0.0))
            current_shares = holdings[code].shares if code in holdings else 0
            current_value = current_shares * price
            diff = total_value * target - current_value
            if abs(diff) <= max(current_value, 1.0) * min_trade_fraction:
                continue
            action = "BUY" if diff > 0 else "SELL"
            shares = int(abs(diff) / price / lot_size) * lot_size
            if shares > 0:
                trades.append(
                    {
                        "code": code,
                        "action": action,
                        "shares": shares,
                        "reason": f"{action} {abs(diff):.0f} ({target * 100:.1f}%)",
                    }
                )

        return trades
