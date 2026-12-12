# Installing KYC Rules Engine for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires the institutional rule grid, parsed KYC records, and an audit-retention
- Dependency note:   environment.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/kyc-rules
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/kyc-rules ~/.agents/skills/kyc-rules
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Apply the KYC rules to this record and produce an outcome."
- "do you have kyc-rules?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/kyc-rules
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
