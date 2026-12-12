# Installing Fundraising BP Planner for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires market, competition, financial, and fundraising inputs; the outline needs no
- Dependency note:   external API.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/fundraising-bp-planner
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/fundraising-bp-planner ~/.agents/skills/fundraising-bp-planner
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Draft a fundraising BP outline for this startup."
- "do you have fundraising-bp-planner?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/fundraising-bp-planner
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
