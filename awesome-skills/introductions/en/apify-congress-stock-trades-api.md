# Congress Stock Trades API

**Congress Stock Trades API** is a structured-data skill for U.S. congressional stock trades and financial
disclosures through Apify..

## Tags

📈 Investment Strategy | 🔍 Pending Verification

## Core Philosophy

- **Reproducibility first**: indicators, screens, and backtests should be reproducible from inputs and
definitions.
- **Signals are not decisions**: technical signals and scores are not buy or sell instructions.
- **Risk before return**: define drawdown, liquidity, and invalidation conditions first.
- **Out-of-sample discipline**: avoid favorable subsamples and disclose overfitting and leakage risks.

## Key Features & Workflow

1. **Data filtering**: filter by person, date, issuer, transaction type, and amount.
2. **Field normalization**: align transaction dates, disclosure dates, assets, and directions.
3. **Issuer mapping**: resolve tickers, companies, and disclosed names.
4. **Timing caveats**: distinguish trade dates from public disclosure dates.
5. **Structured output**: export research-ready JSON data.

## Skills Library Overview

- **Core instructions**: `SKILL.md` defines triggers, workflow, outputs, and boundaries.
- **Reference pack**: 2 methodology and evidence documents.

## Source & Usage Note

- **Source**: GitHub open-source.
- **Verification**: Repository structure and installation paths were reviewed; live market, account, or
- **Verification**:   document outputs were not certified.
- **Dependency**: Requires an Apify account, API token, and access to the congressional disclosure actor.
- **Risk boundary**: This skill supports research and workflow tasks only; it does not provide investment
- **Risk boundary**:   advice or execute trades.

## Installation & Support

Congress Stock Trades API supports the following AI platforms:
- [Zerone](../../zerone/apify-congress-stock-trades-api/INSTALL-en.md)
- [InsightFlow](../../insightflow/apify-congress-stock-trades-api/INSTALL-en.md)

---
For more information, visit: [GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
