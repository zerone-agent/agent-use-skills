# Installing Fixed Income Research for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires bond prices, yield curves, credit spreads, and security terms.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/fixed-income-research
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/fixed-income-research ~/.agents/skills/fixed-income-research
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Analyze changes in this yield curve and credit spreads."
- "do you have fixed-income-research?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/fixed-income-research
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
