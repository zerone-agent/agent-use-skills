# A-Share Quant Stock Picker

**A-Share Quant Stock Picker** is a multi-market stock-selection and portfolio-research engine for A-shares,
Hong Kong, U.S. equities, and ETFs..

## Tags

📈 Investment Strategy | 🔍 Pending Verification

## Core Philosophy

- **Reproducibility first**: indicators, screens, and backtests should be reproducible from inputs and
definitions.
- **Signals are not decisions**: technical signals and scores are not buy or sell instructions.
- **Risk before return**: define drawdown, liquidity, and invalidation conditions first.
- **Out-of-sample discipline**: avoid favorable subsamples and disclose overfitting and leakage risks.

## Key Features & Workflow

1. **Market scan**: build candidate universes by market and criteria.
2. **Portfolio construction**: allocate using sector, factor, and risk budgets.
3. **Strategy backtest**: define execution, costs, slippage, and out-of-sample constraints.
4. **Thesis tracking**: record inclusion logic, validation metrics, and failure conditions.
5. **Review loop**: compare predictions with outcomes and update rules.

## Skills Library Overview

- **Core instructions**: `SKILL.md` defines triggers, workflow, outputs, and boundaries.
- **Reference pack**: 17 methodology and evidence documents.
- **Deterministic helpers**: 93 scripts support calculations and data handling.
- **Agent configuration**: 1 agent-facing files.
- **License**: upstream license retained beside the skill.

## Source & Usage Note

- **Source**: GitHub open-source.
- **Verification**: Repository structure and installation paths were reviewed; live market, account, or
- **Verification**:   document outputs were not certified.
- **Dependency**: Requires a Python data and backtesting environment, market-data access, and local
- **Dependency**:   configuration; see SKILL.md for details.
- **Risk boundary**: This skill supports research and workflow tasks only; it does not provide investment
- **Risk boundary**:   advice or execute trades.

## Installation & Support

A-Share Quant Stock Picker supports the following AI platforms:
- [Zerone](../../zerone/stockaskill/INSTALL-en.md)
- [InsightFlow](../../insightflow/stockaskill/INSTALL-en.md)

---
For more information, visit: [GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
