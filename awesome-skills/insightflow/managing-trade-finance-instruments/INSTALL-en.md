# Installing Trade Finance Instruments for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires trade documents, contract terms, and sanctions or compliance screening data.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/managing-trade-finance-instruments
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/managing-trade-finance-instruments ~/.agents/skills/managing-trade-finance-instruments
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Review discrepancies and risks in this letter-of-credit document set."
- "do you have managing-trade-finance-instruments?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/managing-trade-finance-instruments
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
