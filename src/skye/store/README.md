<p align="center">
  <img src="../../../.github/assets/components/store.svg" alt="store" width="100%">
</p>

# store

*lake*

External state behind one Port: in memory, a file, DynamoDB, Redis, PostgreSQL.

This page is a map of the folder for someone reading the code. It is not shipped in the wheel, and it
says nothing that the documentation does not: follow the links.

| Folder or file | What is there |
|---|---|
| `plugins/` | The built-in plugin of ``store``: one folder per backend, registered by text (and 7.5). |
| `_common.py` | What every backend of ``store`` shares: the clock, the expiry rule and the error wrapping. |
| `conformance.py` | The public conformance suite of the storage Ports. |
| `factory.py` | Create a backend by name and add backends from outside Skye. |
| `namespace.py` | A namespace over a store: ``namespaced(store, "router")`` puts a prefix on every key. |

| To | Go to |
|---|---|
| see it run | [examples](../../../examples/store/) |
| look up a name | [API reference](../../../docs/reference/api/store.md) |
| change the component | [spec](../../../.kiro/specs/1-adapters-store/) (requirements, design, tasks) |
