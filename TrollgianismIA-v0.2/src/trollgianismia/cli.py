import sys

from .config import load_settings
from .engine import TrollgianismIA
from .memory import MemoryStore
from .providers import OllamaProvider


def build_engine() -> TrollgianismIA:
    settings = load_settings()
    if settings.provider != "ollama":
        raise ValueError(
            f"Provedor '{settings.provider}' ainda não implementado. "
            "Por enquanto, use TROLLGIANISMIA_PROVIDER=ollama."
        )
    provider = OllamaProvider(settings.ollama_url, settings.model)
    memory = MemoryStore(settings.db_path)
    return TrollgianismIA(provider, memory, settings.system_prompt)


def main() -> None:
    try:
        engine = build_engine()
    except Exception as exc:
        print(f"Erro ao iniciar: {exc}", file=sys.stderr)
        raise SystemExit(1)

    print("TrollgianismIA v0.2 — digite /sair para encerrar e /limpar para apagar o histórico.")
    while True:
        try:
            message = input("\\nVocê: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\\nAté mais.")
            break

        if not message:
            continue
        if message.lower() in {"/sair", "/exit", "/quit"}:
            print("Até mais.")
            break
        if message.lower() == "/limpar":
            engine.memory.clear("default")
            print("Histórico desta conversa apagado.")
            continue

        try:
            print(f"\\nTrollgianismIA: {engine.chat(message)}")
        except Exception as exc:
            print(f"\\nErro: {exc}", file=sys.stderr)
