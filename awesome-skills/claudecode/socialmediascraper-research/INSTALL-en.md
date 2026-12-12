# Installing SocialMediaScraper Research Skills for Claude Code

## Prerequisites

- Claude Code with the plugin CLI, Git, and permission to install a local instruction plugin.
- Read the original MIT license and workflow instructions before enabling them.
- No API key or prepaid data balance is needed to install the instructions or plan the synthetic USD 0 example.

## Installation Steps

### 1. Clone and inspect the checked source

```bash
git clone https://github.com/aistudio12/socialmediascraper-skills.git socialmediascraper-skills
git -C socialmediascraper-skills checkout e42723077247538117c5dd5c92c65c65d85ba50a
```

Inspect LICENSE, .claude-plugin manifests and skills/ before installation. The fixed snapshot contains 20 workflows.

### 2. Add the local marketplace and install its plugin

Run these from the parent directory containing the clone:

```bash
claude plugin validate ./socialmediascraper-skills
claude plugin marketplace add ./socialmediascraper-skills --scope local
claude plugin install socialmediascraper-research@socialmediascraper-skills --scope local
claude plugin list
```

These are local-scope plugin commands; do not run them in a project where you have not reviewed the instructions.
The actual check used an already-downloaded, byte-matched local copy in an isolated configuration.
The clone command is an installation instruction, not a claimed network-install test.

### 3. Verify the installed files and limits

The plugin list should show socialmediascraper-research as enabled, version 1.1.0 for this snapshot.
Inspect the plugin's cached skills directory and compare all 20 SKILL.md files with the checked source.
The actual local installation check passed these steps. It did not test a Claude conversation or skill activation.

Only after reviewing the instructions may you try the synthetic no-call example in the
[collection introduction](../../introductions/en/socialmediascraper-research.md).
Keep authorized spend at USD 0 and do not supply credentials for that example.

### 4. Configure live data separately, only when authorized

Follow the [official integration instructions](https://socialmediascraper.org/SKILL.md) for hosted MCP or REST.
The customer completes OAuth consent or provides their own supported client secret/API key.
Never store secrets in prompts, reports, source files or URLs. Installation does not authenticate the data service.
Check the chosen operation and current quote; live data requires prepaid balance and can charge per request/page.
Keep request IDs, inspect uncertain results before retrying and stop when the authorized budget is exhausted.

## Updating and Uninstallation

Review upstream changes and choose a new commit deliberately; the pinned snapshot does not auto-update.
Use Claude Code's normal installed-plugin management commands to disable or uninstall this plugin.
Do not delete unrelated skills or change global account configuration as part of cleanup.

## Verification Scope and Getting Help

Checked: real local marketplace add/install/list, version 1.1.0, 20 cached files matching source.
Not checked: host conversation, skill execution, hosted OAuth, current paid endpoint behavior or data results.
Installation is free; data is a separate commercial service. This is not an Agent-Ready certification claim.

- [Website and developer docs](https://socialmediascraper.org/docs/)
- [Pricing and execution costs](https://socialmediascraper.org/pricing/)
- [Original project and MIT license](https://github.com/aistudio12/socialmediascraper-skills)
