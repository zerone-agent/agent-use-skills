# Installing Earnings Analysis for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires filings, disclosures, consensus, and market data; without access, supply the
- Dependency note:   source materials manually.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/doubao-earnings-analysis
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/doubao-earnings-analysis ~/.agents/skills/doubao-earnings-analysis
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Analyze the latest earnings release and expectation gap for this company."
- "do you have doubao-earnings-analysis?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/doubao-earnings-analysis
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
