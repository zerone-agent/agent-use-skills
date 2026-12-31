# Claude Code · FormPine Forms and Surveys

Local validation requires Node.js 18+ on macOS or Linux. Hosted operations require a provider account and browser OAuth. Review the requested scopes and any quota use. Approve publication and site changes separately.

## Install

Use npm in your project directory.

```sh
npx skills add qiayanai/formpine --skill formpine -a claude-code
```

## Verify

From the installed skill directory, check a local sample. Expect valid and local to both be true.

```sh
PINE_NO_ACCOUNT=1 node scripts/formpine.mjs validate --file examples/event-registration.json
```

> Draft a workshop signup with a session picker and optional email. Show me the preview before publishing.

[GitHub](https://github.com/qiayanai/formpine)
