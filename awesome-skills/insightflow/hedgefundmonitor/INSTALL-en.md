# Installing Hedge Fund Monitor for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires network access to the public OFR API; no API key or registration is needed.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/hedgefundmonitor
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/hedgefundmonitor ~/.agents/skills/hedgefundmonitor
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Query recent hedge fund leverage and repo data."
- "do you have hedgefundmonitor?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/hedgefundmonitor
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
