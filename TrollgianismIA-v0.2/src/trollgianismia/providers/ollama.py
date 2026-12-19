from __future__ import annotations

import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from .base import ProviderError


class OllamaProvider:
    """Cliente leve para a API local do Ollama, sem dependências extras."""

    def __init__(
        self,
        base_url: str = "http://127.0.0.1:11434",
        model: str = "qwen2.5:3b",
        timeout: float = 120.0,
    ):
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout

        if not self.base_url.startswith(("http://", "https://")):
            raise ValueError("A URL do Ollama precisa começar com http:// ou https://.")
        if not self.model.strip():
            raise ValueError("O nome do modelo não pode ficar vazio.")
        if self.timeout <= 0:
            raise ValueError("timeout precisa ser maior que zero.")

    def reply(self, messages: list[dict[str, str]]) -> str:
        if not messages:
            raise ValueError("A lista de mensagens não pode ficar vazia.")

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
        }
        request = Request(
            f"{self.base_url}/api/chat",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with urlopen(request, timeout=self.timeout) as response:
                result = json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")[:500]
            raise ProviderError(
                f"Ollama respondeu com HTTP {exc.code}: {detail}"
            ) from exc
        except (URLError, TimeoutError, OSError) as exc:
            raise ProviderError(
                f"Não foi possível conectar ao Ollama em {self.base_url}. "
                "Confirme se o Ollama está aberto e se o modelo foi instalado."
            ) from exc
        except json.JSONDecodeError as exc:
            raise ProviderError("O Ollama retornou uma resposta JSON inválida.") from exc

        message = result.get("message", {})
        content = message.get("content") if isinstance(message, dict) else None
        if not isinstance(content, str) or not content.strip():
            raise ProviderError("O Ollama não retornou texto na resposta.")
        return content.strip()
