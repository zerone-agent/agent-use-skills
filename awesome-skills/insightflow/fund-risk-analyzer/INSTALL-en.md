# Installing Fund Risk Analyzer for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires NAV CSV files and Python; install pandas, NumPy, matplotlib, or other script
- Dependency note:   dependencies as needed.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/fund-risk-analyzer
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/fund-risk-analyzer ~/.agents/skills/fund-risk-analyzer
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Compare these funds across annualized return, drawdown, and Sharpe ratio."
- "do you have fund-risk-analyzer?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/fund-risk-analyzer
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
