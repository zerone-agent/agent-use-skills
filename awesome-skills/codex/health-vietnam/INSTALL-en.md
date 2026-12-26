# Install Health Vietnam Skills in Codex

## Prerequisites

Install Codex and open the project where you want to use the clinical reference and nutrition skills. The commands use `curl`.

## Installation

1. From the project root, download the five canonical skill files from [healthvietnam/healthvietnam.com][repo].

```bash
for skill in \
  medical-qa-research \
  lab-result-interpreter \
  nutrition-and-diet-planner \
  maternal-and-family-wellness \
  sea-multilingual-health-navigator; do
  mkdir -p ".agents/skills/$skill"
  curl -fsSL \
    "https://raw.githubusercontent.com/healthvietnam/healthvietnam.com/main/skills/$skill/SKILL.md" \
    -o ".agents/skills/$skill/SKILL.md"
  test -s ".agents/skills/$skill/SKILL.md"
done
```

2. Optionally register Health Vietnam's zero-auth read-only Remote MCP endpoint (`https://healthvietnam.com/mcp`) if your Codex workspace uses MCP tools.

3. Start a fresh Codex session and test with a synthetic non-PHI prompt.

```text
Use nutrition-and-diet-planner to summarize WHO Asia-Pacific BMI cutoffs and daily energy guidance for a hypothetical sedentary adult.
```

## Verify

All five `.agents/skills/*/SKILL.md` files should be present and non-empty, and the response should cite public guidelines cleanly.

## Update and support

Repeat the download loop after reviewing upstream changes to keep your local copy current.
[View the upstream skills][skills] or [report a source issue][issues].

[repo]: https://github.com/healthvietnam/healthvietnam.com
[skills]: https://github.com/healthvietnam/healthvietnam.com/tree/main/skills
[issues]: https://github.com/healthvietnam/healthvietnam.com/issues
