# backend/app/config.py
from pydantic import BaseSettings

class Settings(BaseSettings):
    # FastAPI / server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = False

    # LLM / vLLM / OpenAI
    LLM_PROVIDER: str = "vllm"  # 'vllm' or 'openai'
    VLLM_BASE_URL: str | None = None  # e.g. http://localhost:8000/v1
    OPENAI_API_KEY: str | None = None

    # Embeddings
    EMBEDDING_PROVIDER: str = "openai"
    EMBEDDING_MODEL: str = "text-embedding-3-small"

    # Postgres / pgvector
    DATABASE_URL: str
    VECTOR_TABLE: str = "documents"
    VECTOR_DIM: int = 1536

    # LangGraph
    AGENT_CHECKPOINT_DIR: str = "./.agent_checkpoints"

    # Tools / externals
    CALENDLY_API_KEY: str | None = None
    SMTP_HOST: str | None = None
    SMTP_PORT: int | None = None
    SMTP_USER: str | None = None
    SMTP_PASS: str | None = None
    EMAIL_FROM: str | None = None

    # Firecrawl
    FIRECRAWL_API_KEY: str | None = None
    FIRECRAWL_BASE: str = "https://api.firecrawl.dev"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
