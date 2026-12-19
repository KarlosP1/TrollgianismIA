import requests
from trollgianismia.providers.base import ModelProvider

class OllamaProvider(ModelProvider):
    def __init__(self, base_url: str, model: str, timeout: int = 180):
        self.base_url = base_url.rstrip("/")
        self.model = model.strip()
        self.timeout = timeout
        if not self.model or self.model == "SEU_MODELO":
            raise ValueError("Configure TROLLGIANISMIA_MODEL com o nome de um modelo instalado no Ollama.")

    def generate(self, messages: list[dict[str, str]]) -> str:
        try:
            response = requests.post(
                f"{self.base_url}/api/chat",
                json={"model": self.model, "messages": messages, "stream": False},
                timeout=self.timeout,
            )
            response.raise_for_status()
        except requests.RequestException as exc:
            raise RuntimeError(
                f"Não foi possível acessar o Ollama em {self.base_url}. "
                "Verifique se ele está em execução e acessível."
            ) from exc

        data = response.json()
        content = data.get("message", {}).get("content")
        if not isinstance(content, str):
            raise RuntimeError("O Ollama respondeu em um formato inesperado.")
        return content.strip()
