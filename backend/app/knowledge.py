"""Transparent bilingual lexical retrieval baseline with bounded, overlapping chunks.

This is intentionally a dependency-light baseline. The interface is designed so a
multilingual embedding retriever can replace the scoring implementation later.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable

from .schemas import SourceDocument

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
    if len(paragraph) <= CHUNK_SIZE:
        return [paragraph]

    sentences = _SENTENCE_BOUNDARY.split(paragraph)
    chunks: list[str] = []
    current = ""

    for sentence in sentences:
        # A single unusually long sentence still needs bounded chunks.
        if len(sentence) > CHUNK_SIZE:
            if current:
                chunks.append(current.strip())
                current = ""
            start = 0
            while start < len(sentence):
                end = min(start + CHUNK_SIZE, len(sentence))
                if end < len(sentence):
                    boundary = sentence.rfind(" ", start + CHUNK_SIZE // 2, end)
                    if boundary > start:
                        end = boundary
                piece = sentence[start:end].strip()
                if piece:
                    chunks.append(piece)
                if end >= len(sentence):
                    break
                start = max(start + 1, end - CHUNK_OVERLAP)
            continue

        candidate = f"{current} {sentence}".strip() if current else sentence
        if len(candidate) <= CHUNK_SIZE:
            current = candidate
        else:
            if current:
                chunks.append(current.strip())
            current = sentence

    if current:
        chunks.append(current.strip())

    # Preserve context between adjacent chunks without exceeding the size bound.
    overlapped: list[str] = []
    for index, chunk in enumerate(chunks):
        if index == 0:
            overlapped.append(chunk)
            continue
        previous = chunks[index - 1]
        tail = previous[-CHUNK_OVERLAP:].lstrip()
        combined = f"{tail} {chunk}".strip()
        overlapped.append(combined[:CHUNK_SIZE])
    return overlapped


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
        return len({chunk.document.id for chunk in self._chunks})

    def list_documents(self) -> list[SourceDocument]:
        unique = {chunk.document.id: chunk.document for chunk in self._chunks}
        return sorted(unique.values(), key=lambda document: document.title.casefold())

    def clear(self) -> None:
        self._chunks.clear()

    def add_documents(self, documents: Iterable[SourceDocument]) -> int:
        added = 0
        for document in documents:
            # Re-ingestion replaces all previous chunks for the same document id.
            self._chunks = [
                chunk for chunk in self._chunks
                if chunk.document.id != document.id
            ]
            paragraphs = [
                part.strip()
                for part in re.split(r"\n\s*\n", document.text)
                if part.strip()
            ] or [document.text.strip()]

            for paragraph in paragraphs:
                for text in _split_long_paragraph(paragraph):
                    terms = set(tokenize(text))
                    if terms:
                        self._chunks.append(Chunk(document, text, terms))
                        added += 1
        return added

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
            if not overlap:
                continue
            precision = len(overlap) / len(query_terms)
            recall = len(overlap) / max(1, len(chunk.tokens))
            score = 0.75 * precision + 0.25 * recall
            scored.append((chunk, score))

        return sorted(scored, key=lambda item: item[1], reverse=True)[:top_k]
