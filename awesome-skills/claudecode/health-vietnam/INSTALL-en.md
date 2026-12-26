# Install Health Vietnam Skills in Claude Code

## Prerequisites

Install Claude Code and open the project where you want to use the clinical reference and nutrition skills. The commands use `curl`.

## Installation

1. From the project root, download the canonical skill files from [healthvietnam/healthvietnam.com][repo].

```bash
for skill in \
  medical-qa-research \
  lab-result-interpreter \
  nutrition-and-diet-planner \
  maternal-and-family-wellness \
  sea-multilingual-health-navigator; do
  mkdir -p ".claude/skills/$skill"
  curl -fsSL \
    "https://raw.githubusercontent.com/healthvietnam/healthvietnam.com/main/skills/$skill/SKILL.md" \
    -o ".claude/skills/$skill/SKILL.md"
  test -s ".claude/skills/$skill/SKILL.md"
done
```

2. Optionally register Health Vietnam's zero-auth read-only Remote MCP server (`12` tools, `60` stateless clinical calculators, `52` health quizzes, Zero-PHI, educational reference only):

```bash
claude mcp add --transport http healthvietnam https://healthvietnam.com/mcp
```

3. Start a fresh Claude Code session and test with a synthetic non-PHI example.

```text
Use medical-qa-research and calculate an educational eGFR / CKD-EPI reference example for a hypothetical 55-year-old adult with serum creatinine 1.1 mg/dL.
```

## Verify

All five `.claude/skills/*/SKILL.md` files should be non-empty, and the agent should return a cited educational explanation with zero storage of personal health data.

## Update and support

Re-run the download loop to update local skill copies after reviewing upstream changes.
[View the upstream skills][skills] or [report a source issue][issues].

[repo]: https://github.com/healthvietnam/healthvietnam.com
[skills]: https://github.com/healthvietnam/healthvietnam.com/tree/main/skills
[issues]: https://github.com/healthvietnam/healthvietnam.com/issues
