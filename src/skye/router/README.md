<p align="center">
  <img src="../../../.github/assets/components/router.svg" alt="router" width="100%">
</p>

# router

*jet*

The model router: several targets for one request, routing strategies, health tracking and fallbacks.

This page is a map of the folder for someone reading the code. It is not shipped in the wheel, and it
says nothing that the documentation does not: follow the links.

| Folder or file | What is there |
|---|---|
| `plugins/` | The built-in plugin of ``router``: one folder per routing strategy, registered by text. |
| `config_models.py` | Configuration models for the model router. |
| `conformance.py` | ``check_routing_strategy``: the conformance function of the kind ``router`` owns. |
| `health_tracker.py` | Health and rate limit tracking for model router. |
| `model_router.py` | Unified model router with health tracking, rate limiting, and alias support. |
| `routing_strategies.py` | How the router selects a model: the selector, the base class of a built-in strategy and the lookup of a strategy by name. |
| `skye_file.py` | Read a router from a file: a ``router`` block of a ``.skye`` file, or a JSON object. |

| To | Go to |
|---|---|
| look up a name | [API reference](../../../docs/reference/api/router.md) |
| change the component | [spec](../../../.kiro/specs/2-services-router/) (requirements, design, tasks) |
