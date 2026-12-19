from dataclasses import dataclass
import os
from pathlib import Path

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    provider: str
    ollama_url: str
    model: str
    db_path: Path
    system_prompt: str


def load_settings() -> Settings:
    load_dotenv()
    return Settings(
        provider=os.getenv("TROLLGIANISMIA_PROVIDER", "ollama").strip().lower(),
        ollama_url=os.getenv("TROLLGIANISMIA_OLLAMA_URL", "http://127.0.0.1:11434").rstrip("/"),
        model=os.getenv("TROLLGIANISMIA_MODEL", "llama3.2:3b").strip(),
        db_path=Path(os.getenv("TROLLGIANISMIA_DB_PATH", "data/memory.db")),
        system_prompt=os.getenv(
            "TROLLGIANISMIA_SYSTEM_PROMPT",
            "Você é a TrollgianismIA, uma assistente útil, honesta e cuidadosa.",
        ),
    )
