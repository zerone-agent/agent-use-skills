# KYC Rules Engine

**KYC Rules Engine** is a KYC/AML rules engine that scores parsed records with cited outcomes and escalation
flags..

## Tags

🛡️ Compliance & Risk | 🔍 Pending Verification

## Core Philosophy

- **Traceable rules**: every judgment should cite a rule, evidence item, or regulatory basis.
- **Data minimization**: process only necessary data and protect personal and account information.
- **Risk tiering**: distinguish missing information, suspicious signals, and mandatory escalation.
- **Not legal advice**: output does not replace compliance, legal, or regulatory judgment.

## Key Features & Workflow

1. **Rule grid**: load institutional KYC/AML rules and thresholds.
2. **Risk rating**: assign risk tiers by geography and business type.
3. **Rule-by-rule output**: record outcomes, cited rules, and evidence.
4. **Gaps and escalation**: flag missing items, suspicious signals, and manual review.
5. **Audit trail**: retain inputs, rule versions, and output records.

## Skills Library Overview

- **Core instructions**: `SKILL.md` defines triggers, workflow, outputs, and boundaries.
- **License**: upstream license retained beside the skill.

## Source & Usage Note

- **Source**: GitHub open-source.
- **Verification**: Repository structure and installation paths were reviewed; live market, account, or
- **Verification**:   document outputs were not certified.
- **Dependency**: Requires the institutional rule grid, parsed KYC records, and an audit-retention
- **Dependency**:   environment.
- **Risk boundary**: This skill supports research and workflow tasks only; it does not provide investment
- **Risk boundary**:   advice or execute trades.

## Installation & Support

KYC Rules Engine supports the following AI platforms:
- [Zerone](../../zerone/kyc-rules/INSTALL-en.md)
- [InsightFlow](../../insightflow/kyc-rules/INSTALL-en.md)

---
For more information, visit: [GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
