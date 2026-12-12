# Installing Terms of Service Risk Checker for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires user-supplied terms, agreements, or privacy policies; no external API is needed.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/tos-risk-checker
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/tos-risk-checker ~/.agents/skills/tos-risk-checker
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Audit this user agreement for consumer-risk clauses."
- "do you have tos-risk-checker?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/tos-risk-checker
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
