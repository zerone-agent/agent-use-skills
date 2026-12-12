# QMT Credit Margin Bridge

**QMT Credit Margin Bridge** is a margin-account inspection skill for collateral, available margin, and
credit-trading state through QMT Bridge..

## Tags

📈 Investment Strategy | 🔍 Pending Verification

## Core Philosophy

- **Reproducibility first**: indicators, screens, and backtests should be reproducible from inputs and
definitions.
- **Signals are not decisions**: technical signals and scores are not buy or sell instructions.
- **Risk before return**: define drawdown, liquidity, and invalidation conditions first.
- **Out-of-sample discipline**: avoid favorable subsamples and disclose overfitting and leakage risks.

## Key Features & Workflow

1. **Bridge connection**: confirm QMT Bridge service, account, and endpoint status.
2. **Collateral analysis**: inspect collateral, conversion ratios, and available margin.
3. **Credit-trading data**: read margin balances, liabilities, and purchasable quantities.
4. **Risk checks**: flag maintenance ratios and potential margin-call exposure.
5. **Read-only first**: default to queries; require explicit confirmation for writes.

## Skills Library Overview

- **Core instructions**: `SKILL.md` defines triggers, workflow, outputs, and boundaries.
- **Deterministic helpers**: 3 scripts support calculations and data handling.
- **License**: upstream license retained beside the skill.

## Source & Usage Note

- **Source**: GitHub open-source.
- **Verification**: Repository structure and installation paths were reviewed; live market, account, or
- **Verification**:   document outputs were not certified.
- **Dependency**: Requires a local QMT Bridge service, brokerage permissions, and an enabled margin-trading
- **Dependency**:   account.
- **Risk boundary**: This skill supports research and workflow tasks only; it does not provide investment
- **Risk boundary**:   advice or execute trades.

## Installation & Support

QMT Credit Margin Bridge supports the following AI platforms:
- [Zerone](../../zerone/qmt-bridge-credit-margin/INSTALL-en.md)
- [InsightFlow](../../insightflow/qmt-bridge-credit-margin/INSTALL-en.md)

---
For more information, visit: [GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
