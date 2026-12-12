# Installing Congress Stock Trades API for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires an Apify account, API token, and access to the congressional disclosure actor.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/apify-congress-stock-trades-api
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/apify-congress-stock-trades-api ~/.agents/skills/apify-congress-stock-trades-api
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Retrieve recent U.S. congressional stock-trade disclosures."
- "do you have apify-congress-stock-trades-api?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/apify-congress-stock-trades-api
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
