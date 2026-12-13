"""``temperature`` and ``top_p`` reach the provider only when the caller sets them.

Recent models refuse some sampling values: on Bedrock every active Claude model answers 400 to a
request with both ``temperature`` and ``top_p`` ("cannot both be specified", seen on 2026-12-13 on
Claude Haiku 4.5 and Sonnet 4.6), and D121 records that Anthropic refuses ``temperature`` on the
Claude 5 models. Left out, the model uses its own default.
"""

from __future__ import annotations

from typing import Any

import pytest

import skye
from skye import UserMessage
from skye.base.completion import CompleteRequest

KEYS = {
    "OPENAI_API_KEY": "sk-test",
    "ANTHROPIC_API_KEY": "sk-ant-test",
    "GOOGLE_API_KEY": "g-test",
    "AWS_ACCESS_KEY_ID": "AKIATEST",
    "AWS_SECRET_ACCESS_KEY": "secret",
    "AWS_REGION": "us-east-1",
}


CONFIG: dict[str, dict[str, Any]] = {"google": {"project_id": "p", "location": "us-central1"}}


def _sampling(provider: str, body: dict[str, Any]) -> dict[str, Any]:
    """The sampling fields of a request body, wherever the provider puts them."""
    if provider == "bedrock":
        return dict(body.get("inferenceConfig") or {})
    if provider == "google":
        return dict(body.get("generationConfig") or {})
    return body


@pytest.fixture(autouse=True)
def _keys(monkeypatch: pytest.MonkeyPatch) -> None:
    for name, value in KEYS.items():
        monkeypatch.setenv(name, value)


@pytest.mark.parametrize("provider", ["openai", "anthropic", "bedrock", "google"])
def test_nothing_is_sent_when_nothing_is_given(provider: str) -> None:
    client = skye.provider(provider, **CONFIG.get(provider, {}))
    request = CompleteRequest(messages=[UserMessage(content="Hi")], model="m")
    sampling = _sampling(provider, client._transform_request(request))  # type: ignore[union-attr]
    assert not {"temperature", "top_p", "topP"} & set(sampling)


@pytest.mark.parametrize("provider", ["openai", "anthropic", "bedrock", "google"])
def test_what_is_given_is_sent(provider: str) -> None:
    client = skye.provider(provider, **CONFIG.get(provider, {}))
    request = CompleteRequest(messages=[UserMessage(content="Hi")], model="m", temperature=0.0, top_p=0.5)
    sampling = _sampling(provider, client._transform_request(request))  # type: ignore[union-attr]
    assert sampling["temperature"] == 0.0  # zero is a value, not "not given"
    assert sampling.get("top_p", sampling.get("topP")) == 0.5
