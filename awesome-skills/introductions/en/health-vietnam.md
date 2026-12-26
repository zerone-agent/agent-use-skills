# Health Vietnam Skills

**Health Vietnam** (`v1.2.0`) provides five modular `SKILL.md` skills for evidence-grounded medical Q&A, lab reference interpretation, WHO Asia-Pacific nutrition planning, maternal and family wellness, and multilingual Southeast Asia healthcare navigation.

## Core Philosophy

- Educational reference only: never diagnoses or replaces licensed medical care.
- Zero-PHI and privacy-first: workflows avoid transmitting or storing personal health identifiers.
- Evidence-cited methodology covering localized public Methodology Centers across 15 languages.

## Key Features & Skills

1. `medical-qa-research` — Structured clinical Q&A and evidence-backed calculator interpretation (`60` stateless tools).
2. `lab-result-interpreter` — Reference-range walkthroughs and unit conversions for routine laboratory panels.
3. `nutrition-and-diet-planner` — Asia-Pacific nutrition criteria, caloric calculations, and dietary references.
4. `maternal-and-family-wellness` — Antenatal, pediatric milestone, and family preventive-care reference guides.
5. `sea-multilingual-health-navigator` — Multilingual healthcare terminology and Vietnam BHYT facility lookup (`134,700+` facilities).

## Skills Library Overview

The upstream repository hosts all five `SKILL.md` packages alongside a zero-auth, read-only Streamable HTTP Remote MCP server (`https://healthvietnam.com/mcp`, `12` tools) and OpenAPI specification. License: CC BY 4.0.

## Installation & Support

- [Claude Code](../../claudecode/health-vietnam/INSTALL-en.md)
- [Codex](../../codex/health-vietnam/INSTALL-en.md)

[Source and CC BY 4.0 license][repo] · [Live MCP endpoint & docs][check]

[repo]: https://github.com/healthvietnam/healthvietnam.com
[check]: https://healthvietnam.com/openapi.json
