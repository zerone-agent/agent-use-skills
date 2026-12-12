# Installing A-Share Quant Stock Picker for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires a Python data and backtesting environment, market-data access, and local
- Dependency note:   configuration; see SKILL.md for details.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/stockaskill
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/stockaskill ~/.agents/skills/stockaskill
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Build and backtest a multi-market portfolio from these criteria."
- "do you have stockaskill?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/stockaskill
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
