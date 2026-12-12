# Installing Interactive Brokers CLI for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires IB Gateway or TWS, ibkr-cli, broker-account permissions, and applicable
- Dependency note:   market-data subscriptions.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/ibkr-cli
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/ibkr-cli ~/.agents/skills/ibkr-cli
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Inspect my Interactive Brokers positions and recent orders."
- "do you have ibkr-cli?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/ibkr-cli
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
