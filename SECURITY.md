# Security policy

## Supported versions

Skye is in alpha. Security fixes are made on the latest released version of `skyeai`.

## Reporting a vulnerability

Please do not open a public issue for a security problem.

Report it privately through GitHub Security Advisories: open the [Security tab](https://github.com/ggiallo28/skye/security/advisories/new) of the repository and choose "Report a vulnerability".

Include the affected version, a description of the problem and, if you can, a minimal way to reproduce it. The fix is released first, and the advisory is published afterwards, with credit to the reporter if wanted.

## Scope

In scope: the `skyeai` package, including its request signing, credential handling and the built-in `files` and `shell` toolkits. Out of scope: vulnerabilities in the services Skye calls (LLM providers, AWS) and in third-party libraries that a user installs next to it.
