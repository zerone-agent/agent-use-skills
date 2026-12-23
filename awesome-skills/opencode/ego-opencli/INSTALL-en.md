# Installing ego-opencli for OpenCode

## Prerequisites

- [OpenCode](https://opencode.ai/) installed
- Node.js >= 22.14 installed
- Ego Lite installed locally with `ego-browser` working — see our [Ego Browser install guide](../ego-browser/INSTALL-en.md) (verified on macOS with Ego Lite 0.6.5.39)
- An OpenCLI build with the external browser backend v1 interface — use the `versions.json`-verified commit of [zerone-agent/OpenCLI](https://github.com/zerone-agent/OpenCLI) (official npm 2.2.0 lacks this interface)

## Installation Steps

### 1. Install the Backend Package (Includes the Bundled Skill)

```bash
npm install --prefix ~/.config/opencode/opencli-backend-ego opencli-backend-ego
```

### 2. Link the Skill into OpenCode

```bash
mkdir -p ~/.config/opencode/skills
rm -rf ~/.config/opencode/skills/ego-opencli
ln -s ~/.config/opencode/opencli-backend-ego/node_modules/opencli-backend-ego/skills/ego-opencli ~/.config/opencode/skills/ego-opencli
```

### 3. Configure the Backend Environment

Point OpenCLI at the backend entry in the process environment where OpenCode executes commands:

```bash
export OPENCLI_BACKEND_MODULE="$HOME/.config/opencode/opencli-backend-ego/node_modules/opencli-backend-ego/dist/ego.js"
```

Add this export to your shell profile or agent launcher to persist it. Notes:
- `OPENCLI_EGO_BROWSER` is optional (defaults to `ego-browser` on PATH).
- `OPENCLI_CDP_ENDPOINT` is mutually exclusive with external backends — keep them in separate environments.

### 4. Verify Installation

```bash
opencli doctor --strict
```

Expect `data.backend=external`, `data.check=file-only`, `data.ok=true`. Note: `doctor` checks configuration and files only — for full acceptance, run one real read-only query (e.g., `opencli bilibili hot --limit 2`) in the agent's own Space and confirm cleanup.

Restart OpenCode, then try asking:

- "do you have ego-opencli?"

## Updating

Check compatibility pins in [versions.json](https://github.com/zerone-agents/opencli-backend-ego/blob/main/versions.json), then:

```bash
npm install --prefix ~/.config/opencode/opencli-backend-ego opencli-backend-ego@latest
```

## Uninstallation

```bash
rm -f ~/.config/opencode/skills/ego-opencli
rm -rf ~/.config/opencode/opencli-backend-ego
```

Remove `OPENCLI_BACKEND_MODULE` from your shell profile if you added it.

## Getting Help

- GitHub: https://github.com/zerone-agents/opencli-backend-ego
- Report issues: https://github.com/zerone-agents/opencli-backend-ego/issues
