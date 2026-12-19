from trollgianismia.config import settings
from trollgianismia.engine import Engine
from trollgianismia.memory import ConversationMemory
from trollgianismia.providers.ollama import OllamaProvider

def main():
    try:
        provider = OllamaProvider(settings.ollama_url, settings.model)
        memory = ConversationMemory(settings.database_path)
        engine = Engine(provider, memory)
    except (ValueError, OSError) as exc:
        print(f"Configuração: {exc}")
        return

    print("TrollgianismIA — digite /sair para encerrar.")
    while True:
        try:
            prompt = input("\nVocê: ").strip()
            if prompt.lower() in {"/sair", "/exit", "/quit"}:
                break
            if not prompt:
                continue
            print("\nTrollgianismIA: ", end="", flush=True)
            print(engine.ask(prompt))
        except (KeyboardInterrupt, EOFError):
            print("\nAté mais.")
            break
        except Exception as exc:
            print(f"\nErro: {exc}")
