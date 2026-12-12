# Installing Business Plan Pitch Deck for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires PPTX generation or Office tooling, market materials, and financial forecast
- Dependency note:   inputs.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/business-plan-ppt
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/business-plan-ppt ~/.agents/skills/business-plan-ppt
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Create a fundraising pitch deck for this company."
- "do you have business-plan-ppt?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/business-plan-ppt
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
