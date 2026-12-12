# Installing Due Diligence Checklist for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires project materials, data-room access, and deal-workstream information.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/dd-checklist
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/dd-checklist ~/.agents/skills/dd-checklist
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Generate a due diligence checklist for this acquisition."
- "do you have dd-checklist?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/dd-checklist
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
