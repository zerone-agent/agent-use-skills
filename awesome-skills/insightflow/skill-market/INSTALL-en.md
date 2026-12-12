# Installing Skill Market for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Python installed (recommended: `uv`, but not required)

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

### 2. Symlink Skills

Create a symlink so InsightFlow discovers the skill:

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/skill-market
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/skill-market ~/.agents/skills/skill-market
```

### 3. Verify Installation

Run the following command or restart InsightFlow and try asking:

```bash
python3 ~/.agents/agent-use-skills/awesome-skills/skills/skill-market/scripts/market.py list
```

Or in InsightFlow, try asking:
- "List all available skills in the skill market"
- "do you have skill-market?"

If successful, InsightFlow will automatically recognize and invoke the Skill Market skill workflow.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove the symlink to uninstall:

```bash
rm -rf ~/.agents/skills/skill-market
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues