import pytest

from trollgianismia.memory import MemoryStore


def test_history_is_persistent_and_ordered(tmp_path):
    db = tmp_path / "nested" / "memory.db"
    memory = MemoryStore(db)
    memory.add("chat-a", "user", "Oi")
    memory.add("chat-a", "assistant", "Olá")
    memory.add("chat-b", "user", "Outra conversa")

    reopened = MemoryStore(db)
    assert reopened.history("chat-a") == [
        {"role": "user", "content": "Oi"},
        {"role": "assistant", "content": "Olá"},
    ]


def test_history_limit_returns_latest_in_original_order(tmp_path):
    memory = MemoryStore(tmp_path / "memory.db")
    for n in range(4):
        memory.add("x", "user", str(n))
    assert memory.history("x", limit=2) == [
        {"role": "user", "content": "2"},
        {"role": "user", "content": "3"},
    ]


def test_rejects_invalid_role(tmp_path):
    memory = MemoryStore(tmp_path / "memory.db")
    with pytest.raises(ValueError):
        memory.add("x", "tool", "no")


def test_memory_database_keeps_data_between_operations():
    memory = MemoryStore(":memory:")
    memory.add("chat", "user", "Oi")
    assert memory.history("chat") == [{"role": "user", "content": "Oi"}]
    memory.add("chat", "assistant", "Olá")
    assert memory.history("chat") == [
        {"role": "user", "content": "Oi"},
        {"role": "assistant", "content": "Olá"},
    ]
    memory.clear("chat")
    assert memory.history("chat") == []
    memory.close()
