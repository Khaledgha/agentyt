
"""Configuration settings."""
from dotenv import load_dotenv
import os
load_dotenv()

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # OpenAI Configuration
    openai_api_key: str
    openai_chat_model: str = "gpt-5-mini"
    
    
    class Config:

        from pathlib import Path

        _root_env = Path(__file__).resolve().parents[1] / ".env"
        env_file = str(_root_env) if _root_env.exists() else ".env"
        # Allow extra environment variables in .env so additional keys
        # (e.g. LANGCHAIN_*) don't raise validation errors here.
        extra = 'allow'
        case_sensitive = False


# Global settings instance
settings = Settings()
os.environ['OPENAI_API_KEY'] = settings.openai_api_key