# Installing Fund NAV Calculator for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires holdings, prices, FX, accrual, and expense data plus a reviewable spreadsheet or
- Dependency note:   calculation environment.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/calculating-net-asset-value
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/calculating-net-asset-value ~/.agents/skills/calculating-net-asset-value
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Calculate fund NAV per unit from these holdings and expense data."
- "do you have calculating-net-asset-value?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/calculating-net-asset-value
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
