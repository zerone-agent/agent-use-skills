# Installing Financial Report Reader for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Python 3 and `scripts/analyze_financials.py`; install optional data dependencies required
- Dependency note:   by the script.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/financial-report-reader
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/financial-report-reader ~/.agents/skills/financial-report-reader
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Read this financial report and check for cross-statement anomalies."
- "do you have financial-report-reader?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/financial-report-reader
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
