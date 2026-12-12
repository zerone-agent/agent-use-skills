# Installing Stock Screening for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires market and financial data plus a Python environment for the bundled screening
- Dependency note:   scripts.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/doubao-stock-screening
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/doubao-stock-screening ~/.agents/skills/doubao-stock-screening
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Screen A-share companies against these financial criteria."
- "do you have doubao-stock-screening?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/doubao-stock-screening
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
