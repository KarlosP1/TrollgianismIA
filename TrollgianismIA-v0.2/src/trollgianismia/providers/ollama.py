import httpx


class OllamaProvider:
    def __init__(self, base_url: str, model: str, timeout: float = 120.0):
        if not model:
            raise ValueError("O nome do modelo do Ollama não pode ficar vazio.")
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout

    def reply(self, messages: list[dict[str, str]]) -> str:
        try:
            response = httpx.post(
                f"{self.base_url}/api/chat",
                json={"model": self.model, "messages": messages, "stream": False},
                timeout=self.timeout,
            )
            response.raise_for_status()
        except httpx.ConnectError as exc:
            raise RuntimeError(
                f"Não foi possível conectar ao Ollama em {self.base_url}. "
                "Confira se ele está instalado e em execução."
            ) from exc
        except httpx.HTTPStatusError as exc:
            detail = exc.response.text[:500]
            raise RuntimeError(f"Ollama respondeu com HTTP {exc.response.status_code}: {detail}") from exc
        except httpx.TimeoutException as exc:
            raise RuntimeError("O Ollama demorou demais para responder. Tente novamente.") from exc

        try:
            data = response.json()
            content = data["message"]["content"]
        except (ValueError, KeyError, TypeError) as exc:
            raise RuntimeError("O Ollama retornou uma resposta em formato inesperado.") from exc

        if not isinstance(content, str) or not content.strip():
            raise RuntimeError("O modelo retornou uma resposta vazia.")
        return content.strip()
