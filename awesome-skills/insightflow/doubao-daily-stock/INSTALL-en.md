# Installing Daily Stock Report for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires live quotes, flow data, news and disclosure access, and an HTML viewer; offline
- Dependency note:   use is limited to supplied materials.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/doubao-daily-stock
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/doubao-daily-stock ~/.agents/skills/doubao-daily-stock
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Generate today's daily report for one stock."
- "do you have doubao-daily-stock?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/doubao-daily-stock
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
