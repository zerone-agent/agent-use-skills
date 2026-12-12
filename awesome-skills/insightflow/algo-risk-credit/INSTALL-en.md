# Installing Credit Risk Scoring for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires Python or statistical modeling tools, borrower data, and a governed
- Dependency note:   model-validation process.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/algo-risk-credit
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/algo-risk-credit ~/.agents/skills/algo-risk-credit
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Build a credit scorecard from these borrower records."
- "do you have algo-risk-credit?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/algo-risk-credit
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
