# Installing US Fiscal Data for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires network access to the U.S. Treasury Fiscal Data API; no API key is needed.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/usfiscaldata
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/usfiscaldata ~/.agents/skills/usfiscaldata
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Query recent U.S. Treasury debt and interest-rate data."
- "do you have usfiscaldata?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/usfiscaldata
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
