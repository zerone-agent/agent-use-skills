# Installing Compliance Review Planner for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires scenario, data-flow, and applicable-regulation details; output is not legal
- Dependency note:   advice.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/compliance-review-planner
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/compliance-review-planner ~/.agents/skills/compliance-review-planner
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Generate a compliance checklist for this data product."
- "do you have compliance-review-planner?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/compliance-review-planner
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
