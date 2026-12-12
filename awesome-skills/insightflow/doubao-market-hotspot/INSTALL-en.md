# Installing Market Hotspot Analysis for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires web, announcement, or market-data access; otherwise it works only from
- Dependency note:   user-supplied materials.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/doubao-market-hotspot
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/doubao-market-hotspot ~/.agents/skills/doubao-market-hotspot
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Analyze how a policy event may affect industry structure and market pricing."
- "do you have doubao-market-hotspot?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/doubao-market-hotspot
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
