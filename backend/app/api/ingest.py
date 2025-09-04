# backend/app/api/ingest.py
from fastapi import APIRouter, HTTPException
from ..clients.embeddings_client import embed
from ..clients.pgvector_client import upsert_document, ensure_vector_table
from ..config import settings
from pydantic import BaseModel
import uuid

router = APIRouter()

class IngestDoc(BaseModel):
    content: str
    metadata: dict | None = None
    id: str | None = None

@router.post("/ingest/doc")
async def ingest_doc(doc: IngestDoc):
    """
    Ingests a single document text (e.g., from Firecrawl or PDF parser).
    - embeds
    - upserts into pgvector table
    """
    ensure_vector_table()
    doc_id = doc.id or f"doc-{uuid.uuid4().hex}"
    content = doc.content
    metadata = doc.metadata or {}
    # embed
    vecs = embed([content])
    emb = vecs[0]
    upsert_document(doc_id, content, metadata, emb)
    return {"id": doc_id, "status": "ok"}
