# Installing Sector Heat Analysis for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires sector and index data, flows, news, and policy-source access.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/doubao-finance-sector
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/doubao-finance-sector ~/.agents/skills/doubao-finance-sector
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Analyze today's sector move and its persistence."
- "do you have doubao-finance-sector?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/doubao-finance-sector
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
