<p align="center">
  <img src="../../../.github/assets/components/tools.svg" alt="tools" width="100%">
</p>

# tools

*updraft*

Capabilities for a model: the registry, local functions, remote APIs, the toolkits and the MCP client.

This page is a map of the folder for someone reading the code. It is not shipped in the wheel, and it
says nothing that the documentation does not: follow the links.

| Folder or file | What is there |
|---|---|
| `plugins/` | The built-ins of ``tools``, one folder per kind: ``engines`` and ``toolkits``. |
| `capability_call_handler.py` | Capability call handler for parsing and executing capability calls from provider responses. |
| `capability_models.py` | Capability call and result models for capability execution. |
| `conformance.py` | ``check_mcp_client`` and ``check_toolkit``: the conformance functions of the kinds that ``tools`` owns. |
| `decorator.py` | Decorator for creating capabilities from functions. |
| `exceptions.py` | Custom exceptions for capability support. |
| `local_function.py` | Local function capability implementation. |
| `mcp_boundary.py` | The single conversion point from MCP protocol shapes to Skye types. |
| `mcp_client.py` | Tri-faceted MCP client in ``tools``: tools, prompts and resources behind one Port (Req. |
| `mcp_resource.py` | ``Resource`` for the MCP clients: re-exported from the resource Port in ``base``. |
| `registry.py` | Capability registry for managing and discovering capabilities. |
| `remote_api.py` | Remote API capability implementation. |
| `toolkit.py` | ``Toolkit``: a named set of tools that an agent takes apart from its own. |

## Engine or toolkit?

`plugins/` holds two kinds of built-in, and a new one goes in exactly one of them.

**An engine is a way to do something the library already defined.** It implements a contract (a Port) that
exists whether or not this engine does, and it can be swapped for another engine of the same contract
without the agent noticing: the same calls, the same results, a different dependency or a different
trade-off underneath. The user picks one by name when a client is built, or takes the default. The model
never sees an engine and never calls it.

**A toolkit is something an agent is given to work with.** It is a named set of capabilities that the model
sees in its list of tools and decides to call. Adding one gives the agent an ability it did not have;
removing it takes that ability away. Its options say what it may touch, and toolkits are used side by side,
not one in place of another.

| Ask | Engine | Toolkit |
|---|---|---|
| Does the model see it and call it? | no | yes |
| If it is replaced by another of its kind, what changes for the agent? | nothing | what the agent can do |
| How many are in use at once? | one per contract | as many as the agent is given |
| Who chooses it? | whoever builds the client, by name | whoever builds the agent, in its list |
| What does it promise? | to behave like every other engine of its contract | to stay inside its own options |
| How is it checked? | the conformance check of its contract | the conformance check of a toolkit |

One protocol can need both, and then they are two pieces: the engine speaks the protocol, and a toolkit
hands the agent what the engine reaches. The toolkit holds no protocol code, and the engine knows nothing
of agents. If a piece seems to belong to both folders, it is two pieces.

| To | Go to |
|---|---|
| use it | [guides](../../../docs/guides/tools/) |
| see it run | [examples](../../../examples/tools/) |
| look up a name | [API reference](../../../docs/reference/api/tools.md) |
| change the component | [spec](../../../.kiro/specs/2-services-tools/) (requirements, design, tasks) |
