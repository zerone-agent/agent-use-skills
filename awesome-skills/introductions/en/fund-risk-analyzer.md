# Fund Risk Analyzer

**Fund Risk Analyzer** is a fund risk comparison skill for returns, drawdowns, Sharpe ratios, and
correlations from NAV data..

## Tags

💰 Fund & Asset Allocation | 🔍 Pending Verification

## Core Philosophy

- **Suitability first**: start with goals, horizon, liquidity, risk capacity, and jurisdiction.
- **Product transparency**: compare fees, tracking, holdings, share classes, and true risk.
- **Portfolio context**: evaluate products within household goals and asset allocation.
- **No guarantees**: do not promise returns or replace licensed investment, tax, or legal advice.

## Key Features & Workflow

1. **NAV input**: validate fund NAV series, dates, and frequency.
2. **Return metrics**: calculate annualized returns, volatility, and cumulative performance.
3. **Drawdown and Sharpe**: compare maximum drawdown, Sharpe ratio, and recovery time.
4. **Correlation analysis**: build a fund correlation matrix.
5. **Interpretation**: disclose sample period, survivorship bias, and metric limits.

## Skills Library Overview

- **Core instructions**: `SKILL.md` defines triggers, workflow, outputs, and boundaries.
- **Deterministic helpers**: 1 scripts support calculations and data handling.
- **License**: upstream license retained beside the skill.

## Source & Usage Note

- **Source**: Kimi.
- **Verification**: Repository structure and installation paths were reviewed; live market, account, or
- **Verification**:   document outputs were not certified.
- **Dependency**: Requires NAV CSV files and Python; install pandas, NumPy, matplotlib, or other script
- **Dependency**:   dependencies as needed.
- **Risk boundary**: This skill supports research and workflow tasks only; it does not provide investment
- **Risk boundary**:   advice or execute trades.

## Installation & Support

Fund Risk Analyzer supports the following AI platforms:
- [Zerone](../../zerone/fund-risk-analyzer/INSTALL-en.md)
- [InsightFlow](../../insightflow/fund-risk-analyzer/INSTALL-en.md)

---
For more information, visit: [GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
