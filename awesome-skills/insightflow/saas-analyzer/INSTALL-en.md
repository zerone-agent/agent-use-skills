# Installing SaaS Financial Analyzer for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires Python 3 and user-supplied MRR, customer, acquisition, and churn data.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/saas-analyzer
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/saas-analyzer ~/.agents/skills/saas-analyzer
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Assess business health from these SaaS operating metrics."
- "do you have saas-analyzer?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/saas-analyzer
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
