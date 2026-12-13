---
title: "Try Skye and tell us"
status: current
---

# Try Skye and tell us

Skye is young, and the most useful thing you can give it now is an honest report of the first hour: what worked, what surprised
you, and where you stopped. This page gives you three short paths, each about ten minutes with a key you already have, and says
where to write what you found.

## Before you start

- Python 3.11 or newer, and `pip install skyeai` (see [Install](index.md)). `python -c "import skye; print(skye.__version__)"`
  prints the version: put it in your report.
- The key of one provider in its standard variable: `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, or AWS credentials and `AWS_REGION`
  for Bedrock. Every path below works with any one of them.
- Each path makes a few model calls, so it costs a few cents at most on your account.

## Three paths

Pick one, or do all three in this order.

| Path | What you do | Page |
|---|---|---|
| 1. A first call | Create a client, ask a question, stream the answer, get a structured answer into a dataclass. | [First model call](first-call.md), then [Structured output](../guides/models/structured-output.md) |
| 2. A router with a fallback | Give one name to two models and see the second answer when the first fails. | [First router](first-router.md) |
| 3. A `.skye` file | Write a router or a prompt in a `.skye` file, check it with `skye check`, draw it with `skye render`. | [First .skye file](first-skye-file.md) |

If you deploy on AWS Lambda, [Deploy on AWS Lambda](lambda.md) is a fourth path: a complete function in a 0.61 MB zip.

## What we would like to know

Any of these, in a sentence or two, is a useful report:

- **Where you stopped**, and why: an error, a missing page, a name you could not guess.
- **What surprised you**: an answer, a default, an error message, an argument you expected and did not find.
- **What you compared it with**: what you use today (the SDK of a provider, LiteLLM, LangChain, something else) and what was
  better or worse here.
- **What you would need** to use it in a real project.

## Where to write

- A short report, an opinion or a question: [GitHub Discussions](https://github.com/ggiallo28/skye/discussions).
- A structured report with the details above: [the feedback form](https://github.com/ggiallo28/skye/issues/new?template=feedback.yml).
- Something that does not work as a page says: [a bug report](https://github.com/ggiallo28/skye/issues/new?template=bug_report.yml),
  with the smallest code that shows it.

Remove API keys and other secrets from anything you paste.

## What is not there yet

These are specified and have no released code, so they are not part of the paths above. Memory, safety filters (`guard`),
policies and observability are planned. Agents, teams, flows and the tool gateway are on hold until someone asks for them: if you
need one, that is exactly the feedback we want. In `models`, naming a model by its size instead of its id is specified and waits
for your opinion: its five examples are in `examples/models/`, marked as planned. The state of each is in
[Status and roadmap](../project/roadmap.md).
