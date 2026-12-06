# Installing Giky Visual Planner for Claude Code

## Prerequisites

- Install [Claude Code][claude] and Git. Use a project where you intend to enable the plugin.
- Fetch the marketplace from the public Giky API source. No Giky API key is needed for plugin registration.

## Installation

1. Add the publisher's marketplace to the current project using local scope.
2. Install the plugin using the marketplace-qualified name.

```bash
claude plugin marketplace add --scope local shisan12323/giky-api-claude-code
claude plugin install --scope local giky-api@giky-api-tools
```

## Verification

1. Run `claude plugin list` and look for `giky-api@giky-api-tools` with enabled status.
2. This check returned version 1.0.0 in an isolated Claude Code setup. The installed 20 Skill files matched
   the [reviewed source][source]. This verifies package visibility and content identity.
3. As a separate task, ask for a planning-only brief and specify that generation should stay unsubmitted.
   A live catalogue error leaves the price pending. Any later generation needs approval and the operator's
   account and prepaid credits. See [MCP setup][mcp] and [billing][billing].

## Updating

```bash
claude plugin marketplace update giky-api-tools
claude plugin update --scope local giky-api@giky-api-tools
```

Check `claude plugin list` again after updating. If testing a specific release, compare it to its fixed commit.

## Getting Help

[Giky API][home] · [Reviewed source][source] · [Upstream issues][issues]

[claude]: https://code.claude.com/docs/en/cli-reference
[home]: https://gikyapi.com/
[mcp]: https://gikyapi.com/docs/mcp/
[billing]: https://gikyapi.com/docs/billing/
[source]: https://github.com/shisan12323/giky-api-claude-code/tree/1efedd965dc7fd7d8828892a42f85a3c856f07d9
[issues]: https://github.com/shisan12323/giky-api-claude-code/issues
