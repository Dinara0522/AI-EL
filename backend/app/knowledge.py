"""Transparent bilingual lexical retrieval baseline with bounded, overlapping chunks.

This is intentionally a dependency-light baseline. The interface is designed so a
multilingual embedding retriever can replace the scoring implementation later.
"""
from __future__ import annotations

import re
import sqlite3
from contextlib import closing
from pathlib import Path
from threading import RLock
from dataclasses import dataclass
from typing import Iterable

from .schemas import SourceDocument
from .semantic import SemanticIndex

_WORD_RE = re.compile(r"[\w]+", re.UNICODE)
_SENTENCE_BOUNDARY = re.compile(r"(?<=[.!?。！？])\s+")
STOPWORDS = {
    "ru": {"и", "в", "во", "на", "для", "что", "как", "где", "это", "по", "с"},
    "kk": {"және", "мен", "үшін", "бұл", "қалай", "қайда", "не"},
}
CHUNK_SIZE = 1_200
CHUNK_OVERLAP = 180


def tokenize(text: str) -> list[str]:
    """Normalize Cyrillic/Latin tokens without removing language-specific terms."""
    return [token.casefold() for token in _WORD_RE.findall(text) if len(token) > 1]


def _split_long_paragraph(paragraph: str) -> list[str]:
    """Split long paragraphs near sentence/word boundaries with a small overlap."""
    chunks = []
    start = 0
    while start < len(paragraph):
        end = min(start + CHUNK_SIZE, len(paragraph))
        if end < len(paragraph):
            lower = start + CHUNK_SIZE // 2
            boundaries = list(_SENTENCE_BOUNDARY.finditer(paragraph, lower, end))
            if boundaries:
                end = boundaries[-1].end()
            else:
                space = paragraph.rfind(" ", lower, end)
                if space >= lower:
                    end = space + 1
        chunks.append(paragraph[start:end])
        if end == len(paragraph):
            break
        start = end - CHUNK_OVERLAP
    return chunks


@dataclass
class Chunk:
    document: SourceDocument
    text: str
    tokens: set[str]


class KnowledgeBase:
    def __init__(self, path: Path | None = None) -> None:
        self._path = path
        self.semantic = SemanticIndex()
        self._lock = RLock()
        self._chunks: list[Chunk] = []
        if path is not None:
            with closing(sqlite3.connect(path)) as db:
                db.execute("CREATE TABLE IF NOT EXISTS documents (id TEXT PRIMARY KEY, payload TEXT NOT NULL)")
                for (payload,) in db.execute("SELECT payload FROM documents ORDER BY id"):
                    self._chunks.extend(self._split(SourceDocument.model_validate_json(payload)))

    @property
    def document_count(self) -> int:
        return len({chunk.document.id for chunk in self._chunks})

    def list_documents(self) -> list[SourceDocument]:
        unique = {chunk.document.id: chunk.document for chunk in self._chunks}
        return sorted(unique.values(), key=lambda document: document.title.casefold())

    def clear(self) -> None:
        with self._lock:
            if self._path is not None:
                with closing(sqlite3.connect(self._path)) as db, db:
                    db.execute("DELETE FROM documents")
            self._chunks = []

    @staticmethod
    def _split(document: SourceDocument) -> list[Chunk]:
        chunks = []
        for paragraph in re.split(r"\n\s*\n", document.text.strip()):
            for text in _split_long_paragraph(paragraph):
                terms = set(tokenize(text))
                if terms:
                    chunks.append(Chunk(document, text, terms))
        if not chunks:
            raise ValueError("Document has no searchable text")
        return chunks

    def add_documents(self, documents: Iterable[SourceDocument]) -> int:
        batch = {doc.id: doc for doc in documents}
        additions = [chunk for doc in batch.values() for chunk in self._split(doc)]
        with self._lock:
            updated = [c for c in self._chunks if c.document.id not in batch] + additions
            if self._path is not None:
                with closing(sqlite3.connect(self._path)) as db, db:
                    db.executemany(
                        "INSERT OR REPLACE INTO documents (id, payload) VALUES (?, ?)",
                        [(doc.id, doc.model_dump_json()) for doc in batch.values()],
                    )
            # Publish the complete snapshot only after a successful commit.
            self._chunks = updated
        return len(additions)

    def search(
        self, query: str, language: str, top_k: int = 4
    ) -> list[tuple[Chunk, float]]:
        query_terms = set(tokenize(query)) - STOPWORDS.get(language, set())
        if not query_terms:
            return []

        scored: list[tuple[Chunk, float]] = []
        for chunk in self._chunks:
            if chunk.document.language != language:
                continue
            overlap = query_terms & chunk.tokens
            if not overlap or (len(query_terms) >= 3 and len(overlap) == 1):
                continue
            precision = len(overlap) / len(query_terms)
            recall = len(overlap) / max(1, len(chunk.tokens))
            score = 0.75 * precision + 0.25 * recall
            scored.append((chunk, score))

        results = []
        seen = set()
        for chunk, score in sorted(scored, key=lambda item: -item[1]):
            key = (chunk.document.id, chunk.text)
            if key not in seen:
                seen.add(key)
                results.append((chunk, score))
                if len(results) == top_k:
                    break
        return results
