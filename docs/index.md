---
title: "Skye"
status: current
---

# Skye

**One client for OpenAI, Anthropic, Bedrock, Azure OpenAI and Google, with fallbacks between them and no third-party
dependency.** Skye calls every provider through adapters written on the standard library and routes requests across them with
fallbacks. `pip install skyeai` installs no third-party package, so a Lambda function starts fast and stays small, and the code that
holds your API keys is one package you can read; each release carries a provenance attestation that ties it to this repository.

[Get started](get-started/index.md){ .md-button .md-button--primary }
[See the guides](guides/index.md){ .md-button }

<div class="grid cards" markdown>

-   **Standard library only**

    ---

    Every provider adapter, the router, prompts and the `.skye` tools run on the Python standard library. Extras add a library
    only where you need one, such as a store driver. [Serverless first](concepts/serverless-first.md)

-   **Every provider, one call**

    ---

    `skye.provider("openai" | "anthropic" | "bedrock" | "azure" | "google", ...)` returns a client with the same `complete`,
    `stream` and async methods. [Call a provider](guides/models/call-a-provider.md)

-   **Routing and fallbacks**

    ---

    Aliases over several models, strategies, retries, health tracking and cooldown, with state kept in DynamoDB, Valkey or
    PostgreSQL across invocations. [Routing](guides/routing/aliases-and-fallbacks.md)

-   **One language for configuration**

    ---

    Routers and prompts written in `.skye`, checked by `skye check`, formatted by `skye fmt`, drawn by `skye render`, with a
    VS Code extension. [The .skye language](concepts/skye-language.md)

</div>

## Ten lines

```python
import skye
from skye import UserMessage

client = skye.provider("bedrock", region="us-east-1")  # AWS credentials from the environment, a profile or a role
response = client.complete(messages=[UserMessage(content="Hello!")], model="us.anthropic.claude-sonnet-4-6")
print(response.content)
```

The same router, in `.skye`:

```skye
router "app" {
  route "chat" = ["openai/gpt-4o-mini", "anthropic/claude-haiku"]   # the first is primary, the rest are fallbacks
}
```

## What is in the box

| Area | Status | Start here |
|---|---|---|
| Model providers (LLMs, embeddings, structured output, streaming) | released | [Call a provider](guides/models/call-a-provider.md) |
| Router (aliases, strategies, fallbacks, health) | released | [Aliases and fallbacks](guides/routing/aliases-and-fallbacks.md) |
| Prompts in `.skye` | released | [Write a prompt](guides/prompts/write-a-prompt.md) |
| Tools: local functions, remote APIs, MCP client, toolkits | released | [Local functions](guides/tools/local-functions.md) |
| State backends (memory, file, DynamoDB, Valkey/Redis, PostgreSQL) | released | [Choose a backend](guides/state/choose-a-backend.md) |
| Plugins: your own provider, backend, toolkit, routing strategy or agent, with one object, `skye.Plugins()` | released | [Write a plugin](guides/extend/write-a-plugin.md) |
| Agents, memory, guard, policy, gateway, teams, flows | planned | [Status and roadmap](project/roadmap.md) |

## Find your way

- [Get started](get-started/index.md): install, a first call, a first router, a first `.skye` file, Lambda.
- [Guides](guides/index.md): how to do one thing, with code that runs.
- [Concepts](concepts/index.md): how Skye is built and why.
- [Reference](reference/index.md): the Python API, the CLI, the language, the configuration keys and the extras.
- [Status and roadmap](project/roadmap.md), [Size and load budgets](project/budgets.md), [Contributing](project/contributing.md),
  [Glossary](project/glossary.md).
