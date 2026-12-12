# Installing Company One-Pager for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires filings, annual reports, and public-source access; the base one-pager needs no
- Dependency note:   extra API.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/pai-company-one-pager
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/pai-company-one-pager ~/.agents/skills/pai-company-one-pager
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Create a company one-pager for this business."
- "do you have pai-company-one-pager?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/pai-company-one-pager
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
