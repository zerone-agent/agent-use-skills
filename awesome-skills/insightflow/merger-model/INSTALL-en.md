# Installing Merger Model for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires consideration terms, both companies' financials, synergy assumptions, and a
- Dependency note:   workbook environment.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/merger-model
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/merger-model ~/.agents/skills/merger-model
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Model EPS accretion or dilution for this acquisition."
- "do you have merger-model?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/merger-model
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
