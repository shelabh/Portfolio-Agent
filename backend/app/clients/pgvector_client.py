# backend/app/clients/pgvector_client.py
from sqlalchemy import create_engine, text
from typing import List, Dict, Any
from ..config import settings
import json

engine = create_engine(settings.DATABASE_URL, future=True)

def ensure_vector_table():
    dim = settings.VECTOR_DIM
    with engine.begin() as conn:
        conn.execute(text(f"CREATE EXTENSION IF NOT EXISTS vector;"))
        conn.execute(text(
            f"""
            CREATE TABLE IF NOT EXISTS {settings.VECTOR_TABLE} (
                id TEXT PRIMARY KEY,
                content TEXT,
                metadata JSONB,
                embedding VECTOR({dim})
            );
            """
        ))

def upsert_document(doc_id: str, content: str, metadata: Dict[str, Any], embedding: List[float]):
    with engine.begin() as conn:
        conn.execute(
            text(
                f"""
                INSERT INTO {settings.VECTOR_TABLE} (id, content, metadata, embedding)
                VALUES (:id, :content, :metadata::jsonb, :embedding)
                ON CONFLICT (id) DO UPDATE SET content=EXCLUDED.content, metadata=EXCLUDED.metadata, embedding=EXCLUDED.embedding;
                """
            ),
            {"id": doc_id, "content": content, "metadata": json.dumps(metadata), "embedding": embedding},
        )

def query_similar(embedding: List[float], top_k: int = 5):
    # Use cosine/inner product operations depending on your pgvector operator choice (<->, <#>, etc.)
    with engine.connect() as conn:
        sql = text(
            f"""
            SELECT id, content, metadata, embedding <#> :q AS distance
            FROM {settings.VECTOR_TABLE}
            ORDER BY embedding <#> :q
            LIMIT :k
            """
        )
        rows = conn.execute(sql, {"q": embedding, "k": top_k}).fetchall()
        results = []
        for r in rows:
            results.append({"id": r.id, "content": r.content, "metadata": json.loads(r.metadata), "distance": r.distance})
        return results
