# Installing Investment Memo for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires DOCX/PDF generation tooling; plain-text drafts need no additional dependency.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/investment-memo
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/investment-memo ~/.agents/skills/investment-memo
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Draft an investment memo outline."
- "do you have investment-memo?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/investment-memo
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
