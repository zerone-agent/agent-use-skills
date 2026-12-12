# Installing Tokenized Securities Info for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires network or MCP access to Binance Web3; regional restrictions may apply.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/binance-tokenized-securities-info
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/binance-tokenized-securities-info ~/.agents/skills/binance-tokenized-securities-info
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Inspect on-chain market data and status for this tokenized U.S. equity."
- "do you have binance-tokenized-securities-info?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/binance-tokenized-securities-info
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
