# KYC Document Parser

**KYC Document Parser** is a KYC onboarding parser that extracts identity, ownership, control, funds, and
document fields..

## Tags

🛡️ Compliance & Risk | 🔍 Pending Verification

## Core Philosophy

- **Traceable rules**: every judgment should cite a rule, evidence item, or regulatory basis.
- **Data minimization**: process only necessary data and protect personal and account information.
- **Risk tiering**: distinguish missing information, suspicious signals, and mandatory escalation.
- **Not legal advice**: output does not replace compliance, legal, or regulatory judgment.

## Key Features & Workflow

1. **Document inventory**: identify identity, address, company, and beneficial-owner files.
2. **Identity fields**: extract names, identifiers, addresses, and contact details.
3. **Ownership and control**: parse equity, directors, and ultimate controllers.
4. **Source of funds**: extract source-of-funds and source-of-wealth information.
5. **Structured output**: produce fields and gaps for the rules engine.

## Skills Library Overview

- **Core instructions**: `SKILL.md` defines triggers, workflow, outputs, and boundaries.
- **License**: upstream license retained beside the skill.

## Source & Usage Note

- **Source**: GitHub open-source.
- **Verification**: Repository structure and installation paths were reviewed; live market, account, or
- **Verification**:   document outputs were not certified.
- **Dependency**: Requires onboarding documents, OCR or text extraction, and secure processing; never commit
- **Dependency**:   personal data.
- **Risk boundary**: This skill supports research and workflow tasks only; it does not provide investment
- **Risk boundary**:   advice or execute trades.

## Installation & Support

KYC Document Parser supports the following AI platforms:
- [Zerone](../../zerone/kyc-doc-parse/INSTALL-en.md)
- [InsightFlow](../../insightflow/kyc-doc-parse/INSTALL-en.md)

---
For more information, visit: [GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
