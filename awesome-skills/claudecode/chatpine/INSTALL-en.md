# Claude Code · ChatPine Website Support

Local validation requires Node.js 18+ on macOS or Linux. Hosted operations require a provider account and browser OAuth. Review the requested scopes and any quota use. Approve publication and site changes separately.

## Install

Use npm in your project directory.

```sh
npx skills add qiayanai/chatpine --skill chatpine -a claude-code
```

## Verify

From the installed skill directory, check a local sample. Expect valid and local to both be true.

```sh
PINE_NO_ACCOUNT=1 node scripts/chatpine.mjs validate --file examples/returns.json
```

> Draft answers from my returns guide. Show a diff and propose two test questions before updating the site.

[GitHub](https://github.com/qiayanai/chatpine)
