<p align="center">
  <img src="../../../.github/assets/components/prompts.svg" alt="prompts" width="100%">
</p>

# prompts

*cirrus*

Prompts as data: loaders, role-based messages, templates and the output format.

This page is a map of the folder for someone reading the code. It is not shipped in the wheel, and it
says nothing that the documentation does not: follow the links.

| Folder or file | What is there |
|---|---|
| `templates/` | The bundled prompts (``*.skye`` prompt blocks, D60) loaded by `skye.prompts.loaders`. |
| `conformance.py` | ``check_template_filter``: the conformance function of the kind ``prompts`` owns. |
| `engine.py` | Tiny standard-library template engine for Skye prompts: interpolation only. |
| `loaders.py` | Template loaders for Skye prompts (structure). |
| `messages.py` | Role-based message building for Skye prompts (structure). |
| `output_format.py` | Instructions that ask a model to answer in a given format: JSON, a Markdown table or XML. |
| `skye_prompts.py` | Renderer for the ``prompt`` block of ``.skye`` files (version 1). |

| To | Go to |
|---|---|
| use it | [guides](../../../docs/guides/prompts/) |
| see it run | [examples](../../../examples/prompts/) |
| look up a name | [API reference](../../../docs/reference/api/prompts.md) |
| change the component | [spec](../../../.kiro/specs/2-services-prompts/) (requirements, design, tasks) |
