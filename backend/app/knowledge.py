"""Small, dependency-light retrieval layer. Replaceable by pgvector later."""
from __future__ import annotations
import re
from dataclasses import dataclass
from typing import Iterable
from .schemas import SourceDocument

_WORD_RE = re.compile(r"[\w]+", re.UNICODE)
STOPWORDS = {
    "ru": {"и", "в", "во", "на", "для", "что", "как", "где", "это", "по", "с"},
    "kk": {"және", "мен", "үшін", "бұл", "қалай", "қайда", "не"},
}

def tokenize(text: str) -> list[str]:
    return [t.casefold() for t in _WORD_RE.findall(text) if len(t) > 1]

@dataclass
class Chunk:
    document: SourceDocument
    text: str
    tokens: set[str]

class KnowledgeBase:
    def __init__(self) -> None:
        self._chunks: list[Chunk] = []

    @property
    def document_count(self) -> int:
        return len({c.document.id for c in self._chunks})

    def list_documents(self) -> list[SourceDocument]:
        unique = {c.document.id: c.document for c in self._chunks}
        return sorted(unique.values(), key=lambda doc: doc.title.casefold())

    def clear(self) -> None:
        self._chunks.clear()

    def add_documents(self, documents: Iterable[SourceDocument]) -> int:
        added = 0
        for doc in documents:
            # Replace an existing document atomically by id.
            self._chunks = [c for c in self._chunks if c.document.id != doc.id]
            paragraphs = [p.strip() for p in re.split(r"\n\s*\n", doc.text) if p.strip()]
            if not paragraphs:
                paragraphs = [doc.text.strip()]
            for paragraph in paragraphs:
                terms = set(tokenize(paragraph))
                if terms:
                    self._chunks.append(Chunk(doc, paragraph[:4_000], terms))
                    added += 1
        return added

    def search(self, query: str, language: str, top_k: int = 4) -> list[tuple[Chunk, float]]:
        q = set(tokenize(query)) - STOPWORDS.get(language, set())
        if not q:
            return []
        scored: list[tuple[Chunk, float]] = []
        for chunk in self._chunks:
            if chunk.document.language != language:
                continue
            overlap = q & chunk.tokens
            if not overlap:
                continue
            # Transparent lexical baseline; replace with multilingual embeddings for final RAG.
            precision = len(overlap) / len(q)
            recall = len(overlap) / max(1, len(chunk.tokens))
            score = 0.75 * precision + 0.25 * recall
            scored.append((chunk, score))
        return sorted(scored, key=lambda item: item[1], reverse=True)[:top_k]
