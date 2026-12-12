# Installing Financial Model Builder for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires financial statements, operating assumptions, and a workbook or Python modeling
- Dependency note:   environment.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/doubao-finance-model-builder
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/doubao-finance-model-builder ~/.agents/skills/doubao-finance-model-builder
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Build a three-statement and DCF model from the supplied assumptions."
- "do you have doubao-finance-model-builder?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/doubao-finance-model-builder
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
