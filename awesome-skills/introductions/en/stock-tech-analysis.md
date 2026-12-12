# Stock Technical Analysis

**Stock Technical Analysis** is a technical-analysis skill that calculates common indicators from OHLCV data
and summarizes bullish and bearish signals..

## Tags

📈 Investment Strategy | 🔍 Pending Verification

## Core Philosophy

- **Reproducibility first**: indicators, screens, and backtests should be reproducible from inputs and
definitions.
- **Signals are not decisions**: technical signals and scores are not buy or sell instructions.
- **Risk before return**: define drawdown, liquidity, and invalidation conditions first.
- **Out-of-sample discipline**: avoid favorable subsamples and disclose overfitting and leakage risks.

## Key Features & Workflow

1. **OHLCV input**: confirm instrument, frequency, adjustment, and data quality.
2. **Indicator calculation**: compute moving averages, MACD, RSI, Bollinger Bands, KDJ, and ATR.
3. **Signal summary**: consolidate bullish, bearish, strength, and conflict signals.
4. **Multi-timeframe view**: compare trends and key levels across periods.
5. **Boundary note**: no position sizing, stop-loss, or automated execution.

## Skills Library Overview

- **Core instructions**: `SKILL.md` defines triggers, workflow, outputs, and boundaries.
- **Deterministic helpers**: 1 scripts support calculations and data handling.
- **License**: upstream license retained beside the skill.

## Source & Usage Note

- **Source**: Kimi.
- **Verification**: Repository structure and installation paths were reviewed; live market, account, or
- **Verification**:   document outputs were not certified.
- **Dependency**: Requires OHLCV data and Python; install pandas, NumPy, or other script dependencies as
- **Dependency**:   needed.
- **Risk boundary**: This skill supports research and workflow tasks only; it does not provide investment
- **Risk boundary**:   advice or execute trades.

## Installation & Support

Stock Technical Analysis supports the following AI platforms:
- [Zerone](../../zerone/stock-tech-analysis/INSTALL-en.md)
- [InsightFlow](../../insightflow/stock-tech-analysis/INSTALL-en.md)

---
For more information, visit: [GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
