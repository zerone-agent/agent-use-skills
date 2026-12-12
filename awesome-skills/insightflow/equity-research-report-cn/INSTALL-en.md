# Installing Equity Research Report Generator for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires document-rendering or Office tooling for PDF, DOCX, or PPTX output.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/equity-research-report-cn
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/equity-research-report-cn ~/.agents/skills/equity-research-report-cn
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Create an institutional-style sector research report framework."
- "do you have equity-research-report-cn?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/equity-research-report-cn
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
