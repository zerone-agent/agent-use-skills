# Installing Reinsurance Program Manager for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires reinsurance contracts, loss data, pricing, and reinsurer credit information.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/managing-reinsurance-programs
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/managing-reinsurance-programs ~/.agents/skills/managing-reinsurance-programs
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Analyze the cost and risk of this reinsurance cession structure."
- "do you have managing-reinsurance-programs?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/managing-reinsurance-programs
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
