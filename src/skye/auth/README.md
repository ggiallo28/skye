<p align="center">
  <img src="../../../.github/assets/components/auth.svg" alt="auth" width="100%">
</p>

# auth

*ozone*

Authentication and credentials: strategies, credential sources and a token cache. Authorization is `policy`.

This page is a map of the folder for someone reading the code. It is not shipped in the wheel, and it
says nothing that the documentation does not: follow the links.

| Folder or file | What is there |
|---|---|
| `plugins/` | The built-in plugin of ``auth``: one folder per family of credential sources, registered by text (and 7.6). |
| `cache.py` | A lazy token cache with an expiry margin, and the bearer authenticator built on it. |
| `conformance.py` | ``check_credential_source``: the conformance function of the kind ``auth`` owns. |
| `errors.py` | Errors of the ``auth`` component. |
| `refresh.py` | The 401-refresh-and-retry-once helper shared by the HTTP callers. |
| `registry.py` | The credential-source registry: the one extension point of ``auth``. |
| `rsa_signing.py` | RS256 assertions with the pure-Python ``rsa`` (: not ``google-auth``, not ``cryptography``). |

| To | Go to |
|---|---|
| see it run | [examples](../../../examples/auth/) |
| look up a name | [API reference](../../../docs/reference/api/auth.md) |
| change the component | [spec](../../../.kiro/specs/0-base-auth/) (requirements, design, tasks) |
