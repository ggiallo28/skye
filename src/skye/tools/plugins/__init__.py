# D123: one folder per kind inside ``plugins`` where a component has more than one kind of built-in.
"""The built-ins of ``tools``, one folder per kind: ``engines`` and ``toolkits``.

An engine is an implementation of the MCP client Port, chosen by name (``skyemcp``, ``fastmcp``).
A toolkit is what an agent is given (``files``, ``human``, ``openapi``, ``shell``). Each of the two
folders has its own ``IMPLEMENTATIONS`` and its own ``register``; ``register(registrar)`` here is
the one call the registrar makes for ``tools``, and it calls the engines first and the toolkits
after, importing each folder only then.

The kinds are the inner layout. A built-in is reached by its own name from this package
(``from skye.tools.plugins import files, skyemcp``), whatever folder holds it.

Raises: ``ConfigurationError`` from the registrar when a name is already registered (a plugin that
    wants to replace one passes ``replace=True``).
Missing: nothing is imported by importing this package; the two folders are imported by
    ``register``.
Concurrency: called once per registrar, from one thread.
"""

from __future__ import annotations

import importlib
from typing import Any

#: The kinds of built-in of ``tools``, in registration order; each is a folder of this package.
KINDS: tuple[str, ...] = ("engines", "toolkits")


def register(registrar: Any) -> None:
    """Register the MCP clients and then the toolkits of ``tools``."""
    for kind in KINDS:
        importlib.import_module(f"{__name__}.{kind}").register(registrar)


def __getattr__(name: str) -> Any:
    """A built-in by its own name: ``plugins.<name>`` is the folder ``<name>`` of its kind.

    The kinds are how this package is laid out inside; what it shows is the built-ins. The folder is
    imported when its name is asked for. A name no kind has is an ``AttributeError``, and so is a
    name that two kinds have: the message names them, and the folder is then reached through its
    kind (``plugins.<kind>.<name>``).
    """
    if not name.startswith("_"):
        if name in KINDS:
            return importlib.import_module(f"{__name__}.{name}")
        packages = [importlib.import_module(f"{__name__}.{kind}") for kind in KINDS]
        found = [p for p in packages if name in getattr(p, "IMPLEMENTATIONS", ())]
        if len(found) == 1:
            return importlib.import_module(f"{found[0].__name__}.{name}")
        if found:
            kinds = " and ".join(p.__name__.rpartition(".")[2] for p in found)
            raise AttributeError(
                f"{name!r} is in more than one kind of {__name__!r} ({kinds}): "
                f"use {__name__}.<kind>.{name}"
            )
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
