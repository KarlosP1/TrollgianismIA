from abc import ABC, abstractmethod

class ModelProvider(ABC):
    @abstractmethod
    def generate(self, messages: list[dict[str, str]]) -> str:
        """Recebe mensagens no formato role/content e devolve a resposta do modelo."""
        raise NotImplementedError
