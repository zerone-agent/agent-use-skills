# Installing Announcement Analysis for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires exchange announcements, news, and market-data access; scheduled monitoring needs
- Dependency note:   a data source.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/doubao-announcement-analysis
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/doubao-announcement-analysis ~/.agents/skills/doubao-announcement-analysis
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Interpret a listed-company announcement and assess its impact."
- "do you have doubao-announcement-analysis?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/doubao-announcement-analysis
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
