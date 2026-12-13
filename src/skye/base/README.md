<p align="center">
  <img src="../../../.github/assets/components/base.svg" alt="base" width="100%">
</p>

# base

*stratus*

Messages, completion, errors, configuration and the Ports (the interfaces every other component meets through). Standard library only.

This page is a map of the folder for someone reading the code. It is not shipped in the wheel, and it
says nothing that the documentation does not: follow the links.

| Folder or file | What is there |
|---|---|
| `dsl/` | The ``.skye`` language: parser, checker, expression checker and block models. |
| `interfaces/` | Core interface definitions for Skye. |
| `api_keys.py` | The API-key variables of a provider, read from its profile. |
| `capability_execution.py` | The one primitive that runs a capability call and says how it ended. |
| `capability_schema.py` | Capability registry view for ``base``; ``CapabilitySchema`` is defined once, in ``skye.base.interfaces.capability``. |
| `completion.py` | Completion request and response models for Skye. |
| `config.py` | Configuration models and loading system for Skye. |
| `conformance.py` | The runner that every ``check_<kind>`` function shares. |
| `exceptions.py` | Custom exceptions for Skye. |
| `health.py` | Health monitoring for providers. |
| `http.py` | Minimal stdlib HTTP helper (``urllib.request`` + ``json``), shared by ``models`` and ``tools``. |
| `lazy_import.py` | Thin lazy-import helper over stdlib ``importlib``. |
| `log_event.py` | The structured log event of a model invocation, and the correlation id of its parts. |
| `messages.py` | Message types for Skye conversations. |
| `openai_shape.py` | Accept messages and tool definitions in the OpenAI data shape and return Skye types. |
| `plugins.py` | The registrar: one in-memory table per kind of integration (to 2.5). |
| `profile.py` | The provider profile: everything that is specific to one provider, declared once (to 3.3). |
| `prompt_parts.py` | Prompt parts: a rendered prompt with no provider in it, between ``prompts`` and ``models``. |
| `regions.py` | The cloud region of a provider, read through the rule of its profile. |
| `sync.py` | Run async code from sync code: ``run_sync`` and ``iterate_sync``. |
| `validated.py` | Validated dataclasses for the base contracts, in the standard library only. |

| To | Go to |
|---|---|
| see it run | [examples](../../../examples/base/) |
| change the component | [spec](../../../.kiro/specs/0-base-base/) (requirements, design, tasks) |
