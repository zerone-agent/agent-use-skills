# Installing Commodity Research Outlook for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires commodity supply-demand, inventory, curve, and price data plus report-rendering
- Dependency note:   tools.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/commodity-research-outlook
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/commodity-research-outlook ~/.agents/skills/commodity-research-outlook
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Create a commodity supply-demand and price outlook."
- "do you have commodity-research-outlook?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/commodity-research-outlook
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
