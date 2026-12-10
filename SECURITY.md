# Security

Do not open a public issue for a vulnerability.

## Report a vulnerability

1. Open a [private GitHub security advisory](https://github.com/adamdharris/ai-dlc-playbook/security/advisories/new).
2. Describe the path, the impact, and how to reproduce it.
3. Wait for a response before you publish details.

This repository is mostly documentation. Reports that still matter include leaked secrets in the tree, unsafe GitHub Actions, and defects in `scripts/` or `qa-skills/` that could harm a machine that runs them.

## Maintainer response

The maintainer aims to acknowledge a report within 7 days and to say what happens next within 30 days.

## Secrets in contributions

Never commit credentials, tokens, or keys. Keep secrets in a secrets manager or in local environment variables. `.env` is gitignored.
