"""Narrow, auditable agent tool for searching curated official knowledge."""
from .knowledge import KnowledgeBase

def search_official_knowledge(
    knowledge_base: KnowledgeBase, query: str, language: str, top_k: int = 4
) -> list[dict]:
    results = knowledge_base.search(query=query, language=language, top_k=top_k)
    return [
        {
            "document_id": chunk.document.id,
            "title": chunk.document.title,
            "publisher": chunk.document.publisher,
            "url": str(chunk.document.url),
            "checked_at": chunk.document.checked_at,
            "excerpt": chunk.text,
            "score": round(score, 4),
        }
        for chunk, score in results
    ]
