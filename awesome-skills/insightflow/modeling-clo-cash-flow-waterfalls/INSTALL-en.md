# Installing CLO Cash Flow Waterfall Modeler for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires CLO deal documents, collateral, tranche terms, and default-recovery assumptions.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/modeling-clo-cash-flow-waterfalls
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/modeling-clo-cash-flow-waterfalls ~/.agents/skills/modeling-clo-cash-flow-waterfalls
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Build a CLO waterfall model from these tranche terms."
- "do you have modeling-clo-cash-flow-waterfalls?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/modeling-clo-cash-flow-waterfalls
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
