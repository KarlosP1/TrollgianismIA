from trollgianismia.memory import ConversationMemory

def test_memory_round_trip(tmp_path):
    memory = ConversationMemory(str(tmp_path / "memory.sqlite3"))
    memory.add("test", "user", "Olá")
    memory.add("test", "assistant", "Oi!")
    assert memory.recent("test") == [
        {"role": "user", "content": "Olá"},
        {"role": "assistant", "content": "Oi!"},
    ]

def test_clear_session(tmp_path):
    memory = ConversationMemory(str(tmp_path / "memory.sqlite3"))
    memory.add("test", "user", "Olá")
    memory.clear_session("test")
    assert memory.recent("test") == []
