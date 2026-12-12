# Installing Multi-Stock Comparison for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires multi-company financial and market data; bundled Python scripts support
- Dependency note:   calculations.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/multi-stock-comparison
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/multi-stock-comparison ~/.agents/skills/multi-stock-comparison
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Compare these three companies across operations, valuation, and risk."
- "do you have multi-stock-comparison?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/multi-stock-comparison
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
