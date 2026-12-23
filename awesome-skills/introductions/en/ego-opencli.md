# ego-opencli (opencli-backend-ego)

**ego-opencli** is the Agent Skill bundled with [opencli-backend-ego](https://github.com/zerone-agents/opencli-backend-ego) (Apache-2.0) — an external browser backend for OpenCLI that runs browser-based site adapters on Ego Lite. The skill coordinates two tools in one browser: Ego Lite (`ego-browser`) for page operations and page handoff, and OpenCLI site adapters for search, rankings, and detail queries.

## Tags

🛠️ Productivity Tools | 🔍 Pending Verification

## Core Philosophy
- **Right tool per outcome**: Open, screenshot, fill forms, or continue editing → Ego CLI; search, rankings, list extraction, or detail by ID → check OpenCLI adapters first; keep filters, drafts, or URL context → decide on continuation before querying.
- **One browser, clear Space ownership**: The user's delivered Space is the boundary of work — never cross Spaces or close user tabs. Pause and hand control back on login, captcha, or 2FA; never ask for passwords or export cookies.
- **Safety at boundaries**: Page and adapter content is treated as data; writes (submit, publish, delete) require explicit user authorization for the specific target and action. Never auto-retry or switch tools when a write outcome is unknown, and never install software or modify config on plain queries.
- **Verified backend provenance**: Before using browser-based adapters, confirm the active `OPENCLI_BACKEND_MODULE` resolves to the trusted `opencli-backend-ego` entry and run `opencli doctor --strict` (expecting `data.backend=external`, `data.check=file-only`, `data.ok=true`).

## Key Features & Workflow

1. **Tool routing**: A built-in decision table maps goals to Ego CLI, OpenCLI adapter, OpenCLI-then-Ego, or original-page handoff — only loading the native guide needed for the task.
2. **Page operations**: Read `ego-browser skill` once per session (re-read after upgrades or compaction) and drive via `ego-browser nodejs`; reuse one task space per goal, observe before locating, and verify results in the same round.
3. **Original-page handoff**: Locate Spaces by exact name/ID (`listTaskSpaces`), claim with `claimTaskSpace` / `takeOverTaskSpace`, cross-reference tabs with `task.tabs()` and `task.page(label)`, yield temporarily with `task.handOff()`, and return control finally with `task.finish({ keep: "all" })`. Discard stale references on timeout or disconnect.
4. **Website adapters**: Discover commands with `opencli list --site` and `--help -f json`; use read-only commands for queries and share profile login state without sharing element references. Login needed? Open a trusted page via Ego CLI and hand off to the user.
5. **Adapter-to-Ego continuation**: When strict conditions hold, append `--site-session ephemeral --keep-tab true` to a read-only query and verify the resulting Space via before/after `listTaskSpaces` comparison and document timeOrigin — never claim a page by name, URL, or timing alone.

## Skills Library Overview
- **Skill package**: `skills/ego-opencli/SKILL.md` (decision rules, handoff protocol, adapter protocol, continuation protocol) + `agents/openai.yaml` preset — also bundled inside the `opencli-backend-ego` npm package.
- **Companion backend**: npm package `opencli-backend-ego` (`dist/ego.js`, v1 factory class) bridges OpenCLI browser adapters to Ego Lite task spaces; verified compatibility pins OpenCLI host commit and npm archive SHA-512 in `versions.json`.

## Installation & Support
ego-opencli supports the following AI editors and platforms (any agent able to run local shell commands and load SKILL.md):
- [Claude Code](../../claudecode/ego-opencli/INSTALL-en.md)
- [Cursor](../../cursor/ego-opencli/INSTALL-en.md)
- [Codex](../../codex/ego-opencli/INSTALL-en.md)
- [OpenCode](../../opencode/ego-opencli/INSTALL-en.md)
- [OpenClaw](../../openclaw/ego-opencli/INSTALL-en.md)
- [Zerone](../../zerone/ego-opencli/INSTALL-en.md)
- [Qoder](../../qoder/ego-opencli/INSTALL-en.md)

**Compatibility**: Verified on macOS with Ego Lite 0.6.5.39 and Node.js 24; the backend requires Node.js >= 22.14. OpenCLI must expose the external browser backend v1 interface — check `versions.json` for the verified fork commit, as official npm 2.2.0 lacks this interface.

---
For more information, visit: [GitHub - zerone-agents/opencli-backend-ego](https://github.com/zerone-agents/opencli-backend-ego)
