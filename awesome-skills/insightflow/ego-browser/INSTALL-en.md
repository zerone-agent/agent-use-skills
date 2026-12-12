# Installing ego-browser for InsightFlow

## Prerequisites

- InsightFlow installed
- Node.js installed (for `npx`)
- macOS (a Windows beta is available on the official site)

## Installation Steps

### 1. Install the Skill

```bash
npx skills add github:CitroLabs/ego-lite/skills/ego-browser --agent universal -y -g
mkdir -p ~/.agents/skills
rm -f ~/.agents/skills/ego-browser
ln -s ~/.config/agents/skills/ego-browser ~/.agents/skills/ego-browser
```

The `skills` CLI installs to its Universal global directory. The symlink exposes the skill to InsightFlow without
relying on auto-detection.

### 2. Install the ego lite Browser

The skill depends on the ego lite browser and can bootstrap it:

```bash
sh ~/.agents/skills/ego-browser/scripts/install.sh
```

Then complete the first-run onboarding in the ego lite app: it imports your browser data and registers the `ego-browser`
command on the PATH (usually `~/.local/bin`).

After onboarding, point the symlink at the app-managed skill copy:

```bash
mkdir -p ~/.agents/skills
rm -f ~/.agents/skills/ego-browser
ln -s ~/.local/share/ego/ego-skills ~/.agents/skills/ego-browser
```

### 3. Verify Installation

```bash
export PATH="$HOME/.local/bin:$PATH"
command -v ego-browser
ego-browser skill
```

Restart InsightFlow, then try asking:

- "do you have ego-browser?"

If successful, InsightFlow will automatically recognize and invoke the skill.

## Updating

```bash
ego-browser upgrade
```

The skill is managed by the ego lite app; the symlink always points at the active version.

## Uninstallation

```bash
rm -f ~/.agents/skills/ego-browser
rm -rf ~/.config/agents/skills/ego-browser
```

To fully remove, delete the `ego lite` app from /Applications.

## Getting Help

- Website: https://lite.ego.app/
- Docs: https://lite.ego.app/document/en/docs/ego-browser
- GitHub: https://github.com/CitroLabs/ego-lite
- Report issues: https://github.com/CitroLabs/ego-lite/issues
