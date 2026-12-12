# Installing China Finance Data for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Python 3, the `tushare` package, and valid Tushare Pro credentials stored locally or in a
- Dependency note:   secure environment.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/cn-finance-data
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/cn-finance-data ~/.agents/skills/cn-finance-data
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Query 60 daily bars for one Chinese A-share company."
- "do you have cn-finance-data?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/cn-finance-data
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
