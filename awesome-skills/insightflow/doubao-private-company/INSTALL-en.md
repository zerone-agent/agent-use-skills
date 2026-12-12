# Installing Private Company Assessment for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires the project deck, financial materials, interview notes, and public sources.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/doubao-private-company
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/doubao-private-company ~/.agents/skills/doubao-private-company
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Assess the investment value and risks of this private-market project."
- "do you have doubao-private-company?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/doubao-private-company
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
