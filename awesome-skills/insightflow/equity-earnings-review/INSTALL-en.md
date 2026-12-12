# Installing Equity Earnings Review for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires filings, consensus estimates, and valuation data; DOCX or PDF delivery needs
- Dependency note:   rendering tools.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/equity-earnings-review
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/equity-earnings-review ~/.agents/skills/equity-earnings-review
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Write a sell-side review of the latest earnings release."
- "do you have equity-earnings-review?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/equity-earnings-review
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
