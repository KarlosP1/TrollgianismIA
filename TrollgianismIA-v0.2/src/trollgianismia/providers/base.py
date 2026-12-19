from __future__ import annotations

from typing import Protocol


class ChatProvider(Protocol):
    """Contrato mínimo para provedores de conversa."""

    def reply(self, messages: list[dict[str, str]]) -> str:
        """Recebe mensagens no formato role/content e devolve texto."""
        ...


class ProviderError(RuntimeError):
    """Erro compreensível ao comunicar com um provedor de IA."""
