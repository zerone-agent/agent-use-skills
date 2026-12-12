# Installing Trade Surveillance for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires order, execution, account, and market data plus applicable surveillance rules.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/managing-trade-surveillance
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/managing-trade-surveillance ~/.agents/skills/managing-trade-surveillance
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Analyze these trade alerts for potential manipulation."
- "do you have managing-trade-surveillance?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/managing-trade-surveillance
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
