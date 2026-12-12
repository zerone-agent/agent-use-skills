# Installing DCF Valuation Modeler for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Python 3 and `scripts/dcf_model.py`; install pandas or NumPy locally if the script
- Dependency note:   requires them.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/cashflow-valuation
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/cashflow-valuation ~/.agents/skills/cashflow-valuation
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Run a DCF valuation using supplied cash-flow and discount-rate assumptions."
- "do you have cashflow-valuation?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/cashflow-valuation
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
