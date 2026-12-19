import pytest

from trollgianismia.engine import TrollgianismIA
from trollgianismia.memory import MemoryStore


class FakeProvider:
    def __init__(self, answer="Resposta de teste"):
        self.answer = answer
        self.last_messages = None

    def reply(self, messages):
        self.last_messages = messages
        return self.answer


def test_chat_sends_context_and_saves_both_messages(tmp_path):
    provider = FakeProvider()
    memory = MemoryStore(tmp_path / "memory.db")
    engine = TrollgianismIA(provider, memory, "Você é um teste.")

    assert engine.chat("  Oi  ", "sessao-1") == "Resposta de teste"
    assert provider.last_messages == [
        {"role": "system", "content": "Você é um teste."},
        {"role": "user", "content": "Oi"},
    ]
    assert memory.history("sessao-1") == [
        {"role": "user", "content": "Oi"},
        {"role": "assistant", "content": "Resposta de teste"},
    ]


def test_empty_message_is_rejected(tmp_path):
    engine = TrollgianismIA(FakeProvider(), MemoryStore(tmp_path / "db"), "prompt")
    with pytest.raises(ValueError):
        engine.chat("   ")


def test_failed_provider_does_not_save_user_message(tmp_path):
    class BrokenProvider:
        def reply(self, messages):
            raise RuntimeError("offline")

    memory = MemoryStore(tmp_path / "db")
    engine = TrollgianismIA(BrokenProvider(), memory, "prompt")
    with pytest.raises(RuntimeError):
        engine.chat("Oi")
    assert memory.history("default") == []
