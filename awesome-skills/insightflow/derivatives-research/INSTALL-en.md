# Installing Derivatives Research for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires contract specs, margin parameters, and market data; option calculations may need
- Dependency note:   Python or a spreadsheet.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/derivatives-research
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/derivatives-research ~/.agents/skills/derivatives-research
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Estimate margin and risk exposure for this options portfolio."
- "do you have derivatives-research?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/derivatives-research
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
