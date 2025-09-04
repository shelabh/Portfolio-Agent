# backend/app/clients/embeddings_client.py
from typing import List
from ..config import settings

def openai_embed(texts: List[str], model: str = None):
    import openai
    if not settings.OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY not set")
    openai.api_key = settings.OPENAI_API_KEY
    m = model or settings.EMBEDDING_MODEL
    resp = openai.Embedding.create(model=m, input=texts)
    return [r["embedding"] for r in resp["data"]]

def embed(texts: List[str], model: str = None):
    provider = settings.EMBEDDING_PROVIDER.lower()
    if provider == "openai":
        return openai_embed(texts, model=model)
    raise RuntimeError("Only OpenAI embeddings are implemented in this client. Swap in bge-m3 or local embedding service if desired.")
