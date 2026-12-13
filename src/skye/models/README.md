<p align="center">
  <img src="../../../.github/assets/components/models.svg" alt="models" width="100%">
</p>

# models

*zephyr*

The adapters to every kind of model API (language, embedding and decision models) over one shared standard-library transport: one thin REST adapter per provider, no vendor SDK.

This page is a map of the folder for someone reading the code. It is not shipped in the wheel, and it
says nothing that the documentation does not: follow the links.

| Folder or file | What is there |
|---|---|
| `plugins/` | The built-ins of ``models``, one folder per kind: ``providers`` and ``clouds``. |
| `utilities/` | What a provider is written with: the two wire-format providers and the plain modules a provider builds on. |
| `base.py` | Base provider classes for model and embedding providers. |
| `conformance.py` | ``check_provider`` and ``check_tokenizer``: the conformance functions of the kinds that ``models`` owns. |
| `cost.py` | Cost calculation utilities for model API usage. |
| `decision.py` | Decision models by name: ``create_decision_model`` reads the registrar. |
| `lazy_import.py` | Temporary shim: the lazy-import mechanism now lives in ``skye.base``. |
| `registry.py` | Provider registry for model and embedding providers. |
| `token_counter.py` | Token counting utilities for different model providers. |

## Provider or cloud?

`plugins/` holds two kinds of built-in, and one is built from the other.

**A provider is the models of one maker.** It is what a call is made to, and it is written once. It owns
what belongs to those models wherever they run: the shape of a request and of an answer, the parameters
the models accept and what they are called, which model stands behind each size, how usage is reported
and what the errors mean.

**A cloud is a collection of providers, with its own part on top.** It writes no provider again. It takes
the providers that already exist and returns them with what is specific to the cloud added: the
credentials and how a request is signed, the regions and the address, and how a model is named there. A
provider that comes out of a cloud is the same provider, reached through that cloud.

So adding a cloud is adding a layer, not adding models:

- the providers come first and stand alone: each can be used directly when its maker serves it;
- a cloud is added afterwards and lists which of the existing providers it serves; for each of them it
  supplies only its own part, and the knowledge of the models stays where it was;
- what is set once on the cloud (an account, a region) holds for every provider taken from it;
- a maker whose models are served only inside one cloud is still a provider, written once like the
  others, and that cloud is the one place it is taken from.

| Ask of a piece of knowledge | Goes in |
|---|---|
| Is it about what the models of one maker accept or return? | the provider |
| Is it which model stands behind a size? | the provider |
| Is it true whichever cloud serves the provider, or none? | the provider |
| Is it the same for every provider taken from one place (an account, a region, a signature, an address)? | the cloud |
| Is it the name a model has in one place, or which providers that place serves? | the cloud |

The layer is thin when the cloud serves each maker in that maker's own format: the provider already knows
the format, and the cloud changes only where the request goes and how it is signed. It is thicker when
the cloud has a format of its own for everything it serves: then the cloud also holds the translation,
and still takes the sizes and the parameters from the provider. A piece that is true for one maker never
goes in a cloud, and a piece that is true for a whole place never goes in a provider.

**Today this is an idea, not the code.** `clouds/` holds empty placeholders, and some folders of
`providers/` still stand for a whole place and carry what a cloud would hold. Whether a cloud becomes a
kind of its own is an open decision; until it is taken, nothing is added to `clouds/`.

| To | Go to |
|---|---|
| use it | [guides](../../../docs/guides/models/) |
| see it run | [examples](../../../examples/models/) |
| look up a name | [API reference](../../../docs/reference/api/models.md) |
| change the component | [spec](../../../.kiro/specs/1-adapters-models/) (requirements, design, tasks) |
