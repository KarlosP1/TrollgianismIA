"""Inicialização do servidor HTTP local."""
from __future__ import annotations

import os

from trollgianismia.api import serve
from trollgianismia.engine import TrollgianismIA
from trollgianismia.memory import ConversationMemory
from trollgianismia.providers.ollama import OllamaProvider


def main() -> None:
    provider = OllamaProvider(
        base_url=os.getenv("TROLLGIANISMIA_OLLAMA_URL", "http://127.0.0.1:11434"),
        model=os.getenv("TROLLGIANISMIA_MODEL", "qwen2.5:3b"),
        timeout=float(os.getenv("TROLLGIANISMIA_TIMEOUT", "120")),
    )
    memory = ConversationMemory(os.getenv("TROLLGIANISMIA_DB", "data/memory.sqlite3"))
    engine = TrollgianismIA(
        provider=provider,
        memory=memory,
        system_prompt=os.getenv(
            "TROLLGIANISMIA_SYSTEM_PROMPT",
            "Você é a TrollgianismIA, uma assistente experimental. Seja clara e não invente resultados.",
        ),
        history_limit=int(os.getenv("TROLLGIANISMIA_HISTORY_LIMIT", "30")),
    )
    host = os.getenv("TROLLGIANISMIA_HOST", "127.0.0.1")
    port = int(os.getenv("TROLLGIANISMIA_PORT", "8765"))
    token = os.getenv("TROLLGIANISMIA_API_TOKEN") or None
    print(f"TrollgianismIA API em http://{host}:{port}")
    if host == "0.0.0.0" and not token:
        print("AVISO: API aberta na rede local sem token.")
    serve(engine, host=host, port=port, api_token=token)


if __name__ == "__main__":
    main()
