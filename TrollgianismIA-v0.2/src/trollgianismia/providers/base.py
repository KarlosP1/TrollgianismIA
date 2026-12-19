from typing import Protocol


class ChatProvider(Protocol):
    def reply(self, messages: list[dict[str, str]]) -> str:
        """Recebe mensagens no formato role/content e retorna o texto do modelo."""
