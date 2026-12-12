# Interactive Brokers CLI

**Interactive Brokers CLI** is an operational skill for Interactive Brokers through IB Gateway or TWS and
the ibkr-cli command line..

## Tags

📈 Investment Strategy | 🔍 Pending Verification

## Core Philosophy

- **Reproducibility first**: indicators, screens, and backtests should be reproducible from inputs and
definitions.
- **Signals are not decisions**: technical signals and scores are not buy or sell instructions.
- **Risk before return**: define drawdown, liquidity, and invalidation conditions first.
- **Out-of-sample discipline**: avoid favorable subsamples and disclose overfitting and leakage risks.

## Key Features & Workflow

1. **Connection setup**: install and configure IB Gateway or TWS and ibkr-cli.
2. **Account and positions**: inspect balances, positions, portfolio, and P&L.
3. **Market data**: retrieve quotes, historical bars, and news.
4. **Order management**: prepare, submit, and track orders with explicit confirmation for writes.
5. **Risk boundary**: no automatic execution; the user controls account permissions and subscriptions.

## Skills Library Overview

- **Core instructions**: `SKILL.md` defines triggers, workflow, outputs, and boundaries.
- **Reference pack**: 5 methodology and evidence documents.
- **License**: upstream license retained beside the skill.

## Source & Usage Note

- **Source**: GitHub open-source.
- **Verification**: Repository structure and installation paths were reviewed; live market, account, or
- **Verification**:   document outputs were not certified.
- **Dependency**: Requires IB Gateway or TWS, ibkr-cli, broker-account permissions, and applicable
- **Dependency**:   market-data subscriptions.
- **Risk boundary**: This skill supports research and workflow tasks only; it does not provide investment
- **Risk boundary**:   advice or execute trades.

## Installation & Support

Interactive Brokers CLI supports the following AI platforms:
- [Zerone](../../zerone/ibkr-cli/INSTALL-en.md)
- [InsightFlow](../../insightflow/ibkr-cli/INSTALL-en.md)

---
For more information, visit: [GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
