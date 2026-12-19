from trollgianismia.memory import ConversationMemory
from trollgianismia.providers.base import ModelProvider

SYSTEM_PROMPT = (
    "Você é a TrollgianismIA, uma assistente experimental. "
    "Se não souber algo, diga com clareza. Não invente capacidades ou resultados."
)

class Engine:
    def __init__(self, provider: ModelProvider, memory: ConversationMemory, session_id: str = "default"):
        self.provider = provider
        self.memory = memory
        self.session_id = session_id

    def ask(self, prompt: str) -> str:
        prompt = prompt.strip()
        if not prompt:
            raise ValueError("A mensagem não pode estar vazia.")

        history = self.memory.recent(self.session_id)
        messages = [{"role": "system", "content": SYSTEM_PROMPT}, *history,
                    {"role": "user", "content": prompt}]
        self.memory.add(self.session_id, "user", prompt)
        answer = self.provider.generate(messages)
        self.memory.add(self.session_id, "assistant", answer)
        return answer
