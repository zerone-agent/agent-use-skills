# Installing KYC Document Parser for InsightFlow

## Prerequisites

- InsightFlow installed
- Git installed
- Dependency note: Requires onboarding documents, OCR or text extraction, and secure processing; never
- Dependency note:   commit personal data.

## Installation Steps

### 1. Clone agent-use-skills

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

If you already have the repository, run `git pull` inside it instead.

### 2. Symlink the skill

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/kyc-doc-parse
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/kyc-doc-parse ~/.agents/skills/kyc-doc-parse
```

### 3. Verify installation

Restart InsightFlow, then ask:

- "Parse these onboarding documents into KYC fields."
- "do you have kyc-doc-parse?"

If the skill is installed successfully, InsightFlow can discover and invoke it.

## Updating

```bash
cd ~/.agents/agent-use-skills
git pull
```

## Uninstallation

Remove only the link to this skill:

```bash
rm -rf ~/.agents/skills/kyc-doc-parse
```

## Getting Help

- Report issues: https://github.com/Zerone-Agent/agent-use-skills/issues
