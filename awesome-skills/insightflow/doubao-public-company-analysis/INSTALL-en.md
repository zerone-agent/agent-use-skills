# Installing Public Company Analysis for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires annual reports, disclosures, market data, and industry-source access.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/doubao-public-company-analysis
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/doubao-public-company-analysis ~/.agents/skills/doubao-public-company-analysis
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Analyze this listed company's business model, financial quality, and valuation."
- "do you have doubao-public-company-analysis?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/doubao-public-company-analysis
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
