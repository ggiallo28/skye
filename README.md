<p align="center">
  <img src="https://raw.githubusercontent.com/ggiallo28/skye/main/.github/assets/banner.png" alt="Skye, intelligence that travels light" width="100%">
</p>

# Skye AI

**One client for OpenAI, Anthropic, Bedrock, Azure OpenAI and Google, with fallbacks between them and no third-party dependency.**

> I am sick of installing a pile of dependencies I never use every time I need a generative AI framework. So I wrote one with none.

A modular Python library for GenAI applications, light enough for serverless and with nothing to install besides itself. It has one client for OpenAI, Anthropic, Bedrock, Azure OpenAI and Google, with routing, fallbacks, tools and state on top, all on the standard library. It installs at 1.9 MB and imports in about 20 ms.

No dependencies also means less to trust: every package you install runs with your API keys, and here the code that calls the providers is about 4,900 lines of standard-library Python (`src/skye/models/plugins/providers/` and `src/skye/models/utilities/`, comments and blank lines left out), small enough to read. Each release is built and published from GitHub Actions with a signed provenance attestation, so you can check that the package on PyPI came from this repository.

**[Documentation](https://skye.readthedocs.io/)** · [Quick start](#quick-start-60-seconds) · [Examples](#examples) · [Try it and tell us](#try-it-and-tell-us) · [PyPI](https://pypi.org/project/skyeai/)

[![PyPI](https://img.shields.io/pypi/v/skyeai?label=PyPI)](https://pypi.org/project/skyeai/)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow)](https://opensource.org/licenses/MIT)
[![Documentation](https://img.shields.io/readthedocs/skye?label=Docs)](https://skye.readthedocs.io/)
[![Lambda zip: 0.61 MB](https://img.shields.io/badge/Lambda%20zip-0.61%20MB-2EA44F)](https://skye.readthedocs.io/en/latest/project/budgets/)
[![Built with Kiro](https://img.shields.io/badge/Built%20with-Kiro-790ECB)](https://kiro.dev)

## Quick start (60 seconds)

```bash
pip install skyeai
export AWS_REGION=us-east-1   # and AWS credentials: a profile, environment variables or a role
```

```python
import skye
from skye import UserMessage

client = skye.provider("bedrock")  # credentials and region from the AWS environment
response = client.complete(messages=[UserMessage(content="Hello!")], model="us.anthropic.claude-sonnet-4-6")
print(response.content)
```

The model must be enabled for your account in the Bedrock console. The same call works for `"openai"`, `"anthropic"`, `"azure"` and `"google"`, each with its standard key variable (for example `OPENAI_API_KEY`).

### Two providers, one fallback

The reason to use one client for several providers: your code asks for a name, and when the first model fails the next one answers.

```python
from skye import UserMessage
from skye.router import ModelRouter

router = ModelRouter({"fast": ["openai/gpt-4o-mini", "anthropic/claude-haiku-5-5"]})
response = router.complete(messages=[UserMessage(content="What is 2+2?")], model="fast")
print(response.content, router.last_serving["provider"], router.last_serving["fallback"])
```

Each provider reads its key from its standard variable (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`). The same router can live in a `.skye` file: see [First router](https://skye.readthedocs.io/en/latest/get-started/first-router/).

## Try it and tell us

Skye is young and wants to hear from its first users. [Try Skye and tell us](https://skye.readthedocs.io/en/latest/get-started/feedback/) gives three paths of about ten minutes each (a first call, a router with a fallback, a `.skye` file) with a key you already have, and the questions we would like answered. Write what you found in [Discussions](https://github.com/ggiallo28/skye/discussions) or in the [feedback form](https://github.com/ggiallo28/skye/issues/new?template=feedback.yml).

## How it compares
Measured on 2026-11-28 with [`scripts/compare_footprint.py`](https://github.com/ggiallo28/skye/blob/main/scripts/compare_footprint.py): a clean virtual environment per row, Python 3.13 on macOS arm64, packages from PyPI. Import time is the mean of 5 runs, each in a fresh interpreter (an empty interpreter takes 16 ms; the last column subtracts it, and a few milliseconds are close to the noise of the measure). Run the script to repeat it on your machine.

| Package | Version | Third-party dependencies | Installed size | Import time | Above an empty interpreter |
|---|---|---|---|---|---|
| skyeai | 0.3.1 | 0 | 1.9 MB | 39 ms (`import skye`) | 23 ms |
| litellm | 1.111.0 | 59 | 221.4 MB | 2224 ms (`import litellm`) | 2208 ms |
| langchain | 1.5.2 | 38 | 28.7 MB | 19 ms (`import langchain`) | 3 ms |
| langchain + langchain-openai | 1.5.2 + 1.8.5 | 42 | 44.1 MB | 682 ms (`from langchain_openai import ChatOpenAI`) | 666 ms |

`import langchain` loads almost nothing; the provider package is what you import to call a model, so the last row is the comparable one.

- **Skye**: when the size of the package and the cold start matter, as on AWS Lambda, and you want one client for several providers without third-party libraries.
- **LiteLLM**: when you need the widest list of providers and features (a proxy server, many integrations) and a large install is acceptable.
- **LangChain**: when you build chains, retrievers or agents on its ecosystem of integrations and tooling.

## On AWS Lambda

[`examples/serverless/lambda_zip`](https://github.com/ggiallo28/skye/tree/main/examples/serverless/lambda_zip) is a complete function: `handler.py` calls Bedrock with the
function's role, and `build.sh` packs it with Skye into `function.zip`, 0.61 MB. Deploy it with `aws lambda create-function
--runtime python3.12 --handler handler.handler --zip-file fileb://function.zip`; the steps are in its README.

## Size and speed

| Measured on skyeai 0.3.1 | Value | Limit the CI enforces |
|---|---|---|
| Lambda zip, library and handler ([`examples/serverless/lambda_zip`](https://github.com/ggiallo28/skye/tree/main/examples/serverless/lambda_zip)) | 0.61 MB | 1 MB (AWS: 50 MB) |
| Installed size of the core | 1.9 MB | 2 MB |
| Third-party dependencies of the core | 0 | 0 |
| `import skye` in a fresh interpreter | about 20 ms | 100 ms |

Provider calls go over REST with the standard library and AWS requests are signed with SigV4 in the standard library, so Bedrock needs nothing beyond the Lambda Python runtime. Every extra is optional and loaded only when used. The limits are in [`budgets.toml`](https://github.com/ggiallo28/skye/blob/main/budgets.toml) and the CI fails any change that exceeds them.

## Works today

| Component | What you can use |
|---|---|
| `models` | OpenAI, Anthropic, Bedrock, Azure OpenAI, Google; streaming and async; structured output into dataclasses; embeddings; images in messages; token count and cost |
| `router` | aliases over several models, routing strategies, fallbacks, retries, cooldown; its state in any store |
| `store` | memory, file, DynamoDB, Valkey/Redis, PostgreSQL, Lambda durable functions; one extra per driver |
| `tools` | function calling with local functions and remote APIs; a built-in MCP client; toolkits (`files`, `openapi`, `human`, `shell`) |
| `prompts` | templates and few-shot examples; prompts and routers written in `.skye` files, with shared parts (`include`, `use`, `override`); six bundled prompts and a gallery of 26 to copy |
| `auth` | API keys, SigV4, credential sources and secret managers |
| plugins | your own provider, backend, toolkit, routing strategy or agent with `skye.Plugins()`, and an offline check for each |
| CLI | `skye check`, `fmt`, `render`, `new`, `prompt`, `plugins`, `skill` and `vscode` for `.skye` files |

## Roadmap

The focus is `models`, `router` and `tools`: one small client you can audit. Agents, teams, flows and the tool gateway are specified and on hold until someone asks for them; memory, safety filters (`guard`), policies and observability are specified and have no released code yet. If you need one of them, say so in [Discussions](https://github.com/ggiallo28/skye/discussions). Their state: [Status and roadmap](https://skye.readthedocs.io/en/latest/project/roadmap/).

## Examples

Runnable examples are in [`examples/`](https://github.com/ggiallo28/skye/blob/main/examples/README.md), one folder per topic:

| Folder | What it shows |
|---|---|
| [`examples/basic`](https://github.com/ggiallo28/skye/tree/main/examples/basic) | quick start, async and streaming, configuration, completion requests |
| [`examples/providers`](https://github.com/ggiallo28/skye/blob/main/examples/providers/README.md) | OpenAI, Anthropic, Azure, Bedrock, Google, embeddings, multimodal, structured output, function calling, your own adapter |
| [`examples/routing`](https://github.com/ggiallo28/skye/blob/main/examples/routing/README.md) | the router: strategies, `.skye` configuration, fallbacks, health and usage |
| [`examples/capabilities`](https://github.com/ggiallo28/skye/blob/main/examples/capabilities/README.md) | local functions, remote APIs, function calling, the MCP client |
| [`examples/advanced`](https://github.com/ggiallo28/skye/blob/main/examples/advanced/README.md) | multimodal, structured output, function calling, streaming, prompt engineering, your own provider |
| [`examples/prompts`](https://github.com/ggiallo28/skye/tree/main/examples/prompts) | `.skye` prompts: roles, control flow, few-shot turns, output formats, and a gallery of 26 prompts to copy |
| [`examples/plugins`](https://github.com/ggiallo28/skye/tree/main/examples/plugins) | add a provider, backend, toolkit, routing strategy or agent without changing Skye |
| [`examples/serverless`](https://github.com/ggiallo28/skye/tree/main/examples/serverless) | a handler that creates its client once, and a router with external state |

Every example is run offline against a fake network by `tests/examples`, so it cannot drift from the library.

## Documentation

The documentation is online at **[skye.readthedocs.io](https://skye.readthedocs.io)**; the source of every page is in `docs/`.

| You want to | Page |
|---|---|
| Install and make a first call | [Get started](https://skye.readthedocs.io/en/latest/get-started/) |
| Call a provider, stream, get structured output | [Models guides](https://skye.readthedocs.io/en/latest/guides/models/call-a-provider/) |
| Route across models with fallbacks | [Routing guides](https://skye.readthedocs.io/en/latest/guides/routing/aliases-and-fallbacks/) |
| Write prompts and routers in `.skye` | [The .skye language](https://skye.readthedocs.io/en/latest/concepts/skye-language/), [reference](https://skye.readthedocs.io/en/latest/reference/skye-language/) |
| Add your own provider, backend or toolkit | [Write a plugin](https://skye.readthedocs.io/en/latest/guides/extend/write-a-plugin/) |
| Keep state across invocations | [Choose a store backend](https://skye.readthedocs.io/en/latest/guides/state/choose-a-backend/) |
| Deploy on AWS Lambda | [Deploy on AWS Lambda](https://skye.readthedocs.io/en/latest/get-started/lambda/) |
| Look up a class or a function | [Python API](https://skye.readthedocs.io/en/latest/reference/api/skye/), [CLI](https://skye.readthedocs.io/en/latest/reference/cli/) |
| Understand the design | [Architecture](https://skye.readthedocs.io/en/latest/concepts/architecture/), [Serverless first](https://skye.readthedocs.io/en/latest/concepts/serverless-first/) |
| See what is planned | [Status and roadmap](https://skye.readthedocs.io/en/latest/project/roadmap/) |


## Contributing

See [CONTRIBUTING.md](https://github.com/ggiallo28/skye/blob/main/CONTRIBUTING.md). Fork, create a branch, make your changes with tests, run the code quality checks, and open a pull request. Add a line under Unreleased in [CHANGELOG.md](https://github.com/ggiallo28/skye/blob/main/CHANGELOG.md) for any change a user would notice.

Everyone taking part in the project follows the [Code of Conduct](https://github.com/ggiallo28/skye/blob/main/CODE_OF_CONDUCT.md).

## License

MIT License - see [LICENSE](https://github.com/ggiallo28/skye/blob/main/LICENSE) file for details.

## Support

- **Issues**: [GitHub Issues](https://github.com/ggiallo28/skye/issues)
- **Documentation**: [skye.readthedocs.io](https://skye.readthedocs.io)

## Acknowledgments

Skye AI is inspired by:
- **LangChain** - For pioneering LLM application frameworks
- **LiteLLM** - For provider abstraction patterns
- **Clean Architecture** - For architectural principles
