# Installing Industry Analysis Report for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires industry data, company disclosures, and document tools; supply materials when
- Dependency note:   offline.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/doubao-industry-analysis
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/doubao-industry-analysis ~/.agents/skills/doubao-industry-analysis
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Research this industry's long-term market size and competitive structure."
- "do you have doubao-industry-analysis?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/doubao-industry-analysis
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
