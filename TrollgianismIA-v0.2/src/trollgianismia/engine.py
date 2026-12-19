from .memory import MemoryStore
from .providers.base import ChatProvider


class TrollgianismIA:
    """Orquestra o provedor de linguagem e a memória das conversas."""

    def __init__(
        self,
        provider: ChatProvider,
        memory: MemoryStore,
        system_prompt: str,
        history_limit: int = 30,
    ):
        if not isinstance(system_prompt, str) or not system_prompt.strip():
            raise ValueError("O system_prompt não pode ficar vazio.")
        if not isinstance(history_limit, int) or isinstance(history_limit, bool) or history_limit < 1:
            raise ValueError("history_limit precisa ser um inteiro maior que zero.")
        if not callable(getattr(provider, "reply", None)):
            raise TypeError("O provedor precisa implementar reply(messages).")
        if not callable(getattr(memory, "history", None)) or not callable(getattr(memory, "add", None)):
            raise TypeError("A memória precisa implementar history() e add().")

        self.provider = provider
        self.memory = memory
        self.system_prompt = system_prompt.strip()
        self.history_limit = history_limit

    def chat(self, message: str, conversation_id: str = "default") -> str:
        if not isinstance(message, str) or not message.strip():
            raise ValueError("Digite uma mensagem antes de enviar.")
        if not isinstance(conversation_id, str) or not conversation_id.strip():
            raise ValueError("conversation_id não pode ficar vazio.")

        clean_message = message.strip()
        history = self.memory.history(conversation_id, self.history_limit)
        messages = [{"role": "system", "content": self.system_prompt}, *history]
        messages.append({"role": "user", "content": clean_message})

        answer = self.provider.reply(messages)
        if not isinstance(answer, str) or not answer.strip():
            raise RuntimeError("O provedor de IA retornou uma resposta vazia ou inválida.")

        clean_answer = answer.strip()
        # Só grava a troca depois de receber uma resposta válida.
        self.memory.add(conversation_id, "user", clean_message)
        self.memory.add(conversation_id, "assistant", clean_answer)
        return clean_answer
