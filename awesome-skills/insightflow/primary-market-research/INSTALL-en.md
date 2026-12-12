# Installing Primary Market Research for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires industry data, company materials, deal cases, and PDF, DOCX, or PPTX rendering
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
rm -rf ~/.agents/skills/primary-market-research
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/primary-market-research ~/.agents/skills/primary-market-research
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Create a PE/VC industry research framework."
- "do you have primary-market-research?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/primary-market-research
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
