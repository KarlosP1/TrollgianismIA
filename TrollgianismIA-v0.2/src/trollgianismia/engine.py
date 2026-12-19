from .memory import MemoryStore
from .providers.base import ChatProvider


class TrollgianismIA:
    def __init__(
        self,
        provider: ChatProvider,
        memory: MemoryStore,
        system_prompt: str,
        history_limit: int = 30,
    ):
        self.provider = provider
        self.memory = memory
        self.system_prompt = system_prompt
        self.history_limit = history_limit

    def chat(self, message: str, conversation_id: str = "default") -> str:
        if not message or not message.strip():
            raise ValueError("Digite uma mensagem antes de enviar.")

        history = self.memory.history(conversation_id, self.history_limit)
        messages = [{"role": "system", "content": self.system_prompt}, *history]
        messages.append({"role": "user", "content": message.strip()})

        answer = self.provider.reply(messages)
        if not answer or not answer.strip():
            raise RuntimeError("O provedor de IA retornou uma resposta vazia.")

        self.memory.add(conversation_id, "user", message.strip())
        self.memory.add(conversation_id, "assistant", answer.strip())
        return answer.strip()
