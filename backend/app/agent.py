"""Narrow, auditable agent tool for searching curated official knowledge."""
import re

from .knowledge import KnowledgeBase, tokenize, STOPWORDS


# The service has no location input or distance computation.
PROXIMITY = re.compile(r"\b(?:ближайш\w*|рядом со мной|ең\s+жақын|маған\s+жақын)\b", re.I)

def search_official_knowledge(
    knowledge_base: KnowledgeBase, query: str, language: str, top_k: int = 4,
    retrieval: str = "lexical",
) -> list[dict]:
    if PROXIMITY.search(query):
        return []
    if retrieval == "semantic":
        if not set(tokenize(query)) - STOPWORDS[language]:
            return []
        results = knowledge_base.semantic.search(knowledge_base._chunks, query, language, top_k)
    else:
        results = knowledge_base.search(query=query, language=language, top_k=top_k)
    return [
        {
            "document_id": chunk.document.id,
            "title": chunk.document.title,
            "section": chunk.document.section,
            "source_type": chunk.document.source_type,
            "publisher": chunk.document.publisher,
            "url": str(chunk.document.url),
            "checked_at": chunk.document.checked_at,
            "excerpt": chunk.text,
            "score": round(score, 4),
        }
        for chunk, score in results
    ]
