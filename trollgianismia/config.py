from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    provider: str = os.getenv("TROLLGIANISMIA_PROVIDER", "ollama")
    model: str = os.getenv("TROLLGIANISMIA_MODEL", "")
    ollama_url: str = os.getenv("TROLLGIANISMIA_OLLAMA_URL", "http://127.0.0.1:11434")
    database_path: str = os.getenv("TROLLGIANISMIA_DB", "./data/conversations.sqlite3")

settings = Settings()
