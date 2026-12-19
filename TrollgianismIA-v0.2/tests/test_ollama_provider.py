import json
from urllib.error import URLError

import pytest

from trollgianismia.providers import OllamaProvider, ProviderError


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return json.dumps(self.payload).encode("utf-8")


def test_ollama_sends_chat_payload_and_returns_content(monkeypatch):
    captured = {}

    def fake_urlopen(request, timeout):
        captured["url"] = request.full_url
        captured["timeout"] = timeout
        captured["body"] = json.loads(request.data.decode("utf-8"))
        return FakeResponse({"message": {"content": "  Olá!  "}})

    monkeypatch.setattr("trollgianismia.providers.ollama.urlopen", fake_urlopen)
    provider = OllamaProvider(model="modelo-teste")
    result = provider.reply([{"role": "user", "content": "Oi"}])

    assert result == "Olá!"
    assert captured["url"] == "http://127.0.0.1:11434/api/chat"
    assert captured["body"]["model"] == "modelo-teste"
    assert captured["body"]["stream"] is False


def test_ollama_reports_connection_error(monkeypatch):
    def fail(*args, **kwargs):
        raise URLError("offline")

    monkeypatch.setattr("trollgianismia.providers.ollama.urlopen", fail)
    with pytest.raises(ProviderError, match="Não foi possível conectar"):
        OllamaProvider().reply([{"role": "user", "content": "Oi"}])


def test_ollama_rejects_empty_response(monkeypatch):
    monkeypatch.setattr(
        "trollgianismia.providers.ollama.urlopen",
        lambda *args, **kwargs: FakeResponse({"message": {"content": " "}}),
    )
    with pytest.raises(ProviderError, match="não retornou texto"):
        OllamaProvider().reply([{"role": "user", "content": "Oi"}])


def test_ollama_rejects_invalid_configuration():
    with pytest.raises(ValueError):
        OllamaProvider(base_url="localhost:11434")
    with pytest.raises(ValueError):
        OllamaProvider(model=" ")
