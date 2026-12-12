# Installing Feishu CLI for InsightFlow

## Prerequisites

- InsightFlow installed
- Node.js (npm/npx) installed
- A Feishu/Lark account (app creation and authorization happen in the browser)

## Installation Steps

### 1. Install the lark-cli CLI

```bash
npm install -g @larksuite/cli
```

### 2. Install the AI Agent Skills

```bash
npx skills add larksuite/cli -y -g --agent universal
mkdir -p ~/.agents/skills
for skill in "$HOME"/.config/agents/skills/lark-*; do
  [ -d "$skill" ] || continue
  name="${skill##*/}"
  rm -rf "$HOME/.agents/skills/$name"
  ln -s "$skill" "$HOME/.agents/skills/$name"
done
```

The `skills` CLI installs to its Universal global directory. The loop links every `lark-*` skill into
`~/.agents/skills/` without relying on auto-detection.

### 3. Configure and Log In

```bash
lark-cli config init --new
lark-cli auth login --recommend
```

Both commands print an authorization URL — complete the setup in the browser.

### 4. Verify Installation

```bash
lark-cli auth status
```

Restart InsightFlow, then try asking:

- "Show my Feishu calendar for tomorrow."

If successful, InsightFlow will automatically recognize and invoke the lark-* skills.

## Updating

```bash
npm update -g @larksuite/cli
npx skills add larksuite/cli -y -g --agent universal
```

Re-run the symlink loop in step 2 to link any newly added skills.

## Uninstallation

```bash
rm -rf ~/.agents/skills/lark-*
rm -rf ~/.config/agents/skills/lark-*
npm uninstall -g @larksuite/cli
```

## Getting Help

- GitHub: https://github.com/larksuite/cli
- Report issues: https://github.com/larksuite/cli/issues
