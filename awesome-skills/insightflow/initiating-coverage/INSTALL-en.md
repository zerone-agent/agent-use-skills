# Installing Initiating Coverage Report for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires Python, spreadsheet or workbook tooling, chart libraries, and document rendering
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
rm -rf ~/.agents/skills/initiating-coverage
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/initiating-coverage ~/.agents/skills/initiating-coverage
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Prepare a five-task initiation-coverage workflow for a listed company."
- "do you have initiating-coverage?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/initiating-coverage
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
