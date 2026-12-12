# Installing Quant Research for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires Python, historical datasets, backtesting and statistics libraries, and a
- Dependency note:   controlled out-of-sample environment.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/quant-research
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/quant-research ~/.agents/skills/quant-research
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Turn a factor hypothesis into a reproducible out-of-sample study."
- "do you have quant-research?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/quant-research
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
