<p align="center">
  <img src="../../../.github/assets/components/agents.svg" alt="agents" width="100%">
</p>

# agents

*cyclone*

The agent loop, the built-in agent and its hooks.

This page is a map of the folder for someone reading the code. It is not shipped in the wheel, and it
says nothing that the documentation does not: follow the links.

| Folder or file | What is there |
|---|---|
| `plugins/` | The built-in plugin of ``agents``: the agent types of Skye, one folder each, registered through the registrar. |
| `conformance.py` | ``check_agent``: the conformance function of the kind ``agents`` owns. |
| `registry.py` | Agents registry: the single extension point for agent types. |
| `skills.py` | The seam for the skills: a ``SKILL.md`` given to an agent adds the toolkit ``files`` for its folder. |

| To | Go to |
|---|---|
| see it run | [examples](../../../examples/agents/) |
| change the component | [spec](../../../.kiro/specs/3-runtime-agents/) (requirements, design, tasks) |
