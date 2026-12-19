import pytest

from trollgianismia.engine import TrollgianismIA
from trollgianismia.memory import MemoryStore


class FakeProvider:
    def __init__(self, answer="Resposta de teste"):
        self.answer = answer
        self.received = []

    def reply(self, messages):
        self.received.append(messages)
        return self.answer


def test_chat_sends_system_prompt_and_previous_history(tmp_path):
    memory = MemoryStore(tmp_path / "memory.db")
    provider = FakeProvider()
    engine = TrollgianismIA(provider, memory, "Você é uma IA de teste.")

    assert engine.chat("  Oi  ", "conversa-1") == "Resposta de teste"
    assert provider.received[0] == [
        {"role": "system", "content": "Você é uma IA de teste."},
        {"role": "user", "content": "Oi"},
    ]

    engine.chat("Como vai?", "conversa-1")
    assert provider.received[1][-3:] == [
        {"role": "user", "content": "Oi"},
        {"role": "assistant", "content": "Resposta de teste"},
        {"role": "user", "content": "Como vai?"},
    ]


def test_conversations_are_isolated(tmp_path):
    memory = MemoryStore(tmp_path / "memory.db")
    provider = FakeProvider()
    engine = TrollgianismIA(provider, memory, "Prompt")

    engine.chat("Mensagem A", "A")
    engine.chat("Mensagem B", "B")
    assert len(provider.received[1]) == 2
    assert provider.received[1][1]["content"] == "Mensagem B"


def test_invalid_message_does_not_call_provider(tmp_path):
    memory = MemoryStore(tmp_path / "memory.db")
    provider = FakeProvider()
    engine = TrollgianismIA(provider, memory, "Prompt")

    with pytest.raises(ValueError):
        engine.chat("   ")
    assert provider.received == []


def test_empty_provider_response_is_not_saved(tmp_path):
    memory = MemoryStore(tmp_path / "memory.db")
    provider = FakeProvider("   ")
    engine = TrollgianismIA(provider, memory, "Prompt")

    with pytest.raises(RuntimeError):
        engine.chat("Oi")
    assert memory.history("default") == []


def test_rejects_invalid_history_limit(tmp_path):
    memory = MemoryStore(tmp_path / "memory.db")
    with pytest.raises(ValueError):
        TrollgianismIA(FakeProvider(), memory, "Prompt", history_limit=0)
