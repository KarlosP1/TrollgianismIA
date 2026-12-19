import sqlite3
from pathlib import Path


class MemoryStore:
    """Histórico simples e persistente por conversa."""

    def __init__(self, db_path: str | Path):
        self.db_path = str(db_path)
        self._memory_connection = None

        if self.db_path == ":memory:":
            # Uma conexão permanente é necessária: cada conexão SQLite :memory:
            # cria um banco diferente.
            self._memory_connection = sqlite3.connect(":memory:")
        else:
            path = Path(self.db_path)
            path.parent.mkdir(parents=True, exist_ok=True)

        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        if self._memory_connection is not None:
            return self._memory_connection
        return sqlite3.connect(self.db_path)

    def _initialize(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    conversation_id TEXT NOT NULL,
                    role TEXT NOT NULL CHECK(role IN ('user', 'assistant', 'system')),
                    content TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_messages_conversation "
                "ON messages(conversation_id, id)"
            )

    def add(self, conversation_id: str, role: str, content: str) -> None:
        if role not in {"user", "assistant", "system"}:
            raise ValueError(f"Role inválida: {role}")
        if not isinstance(conversation_id, str) or not conversation_id.strip():
            raise ValueError("conversation_id não pode ficar vazio.")
        if not isinstance(content, str) or not content.strip():
            raise ValueError("A mensagem não pode ficar vazia.")

        with self._connect() as conn:
            conn.execute(
                "INSERT INTO messages(conversation_id, role, content) VALUES (?, ?, ?)",
                (conversation_id, role, content),
            )

    def history(self, conversation_id: str, limit: int = 30) -> list[dict[str, str]]:
        if limit < 1:
            raise ValueError("limit precisa ser maior que zero.")
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT role, content FROM (
                    SELECT id, role, content FROM messages
                    WHERE conversation_id = ?
                    ORDER BY id DESC LIMIT ?
                ) ORDER BY id ASC
                """,
                (conversation_id, limit),
            ).fetchall()
        return [{"role": role, "content": content} for role, content in rows]

    def clear(self, conversation_id: str) -> None:
        with self._connect() as conn:
            conn.execute(
                "DELETE FROM messages WHERE conversation_id = ?",
                (conversation_id,),
            )

    def close(self) -> None:
        """Fecha a conexão permanente quando o banco é em memória."""
        if self._memory_connection is not None:
            self._memory_connection.close()
            self._memory_connection = None
