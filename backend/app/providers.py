"""Provider contracts. Stage 1 runs locally without model calls."""
from typing import Protocol, Sequence

from .schemas import Citation, Language


class MultilingualEmbeddings(Protocol):
    def embed(self, texts: Sequence[str], language: Language) -> Sequence[Sequence[float]]:
        """Return one vector per input in order, sharing a space across languages."""
        ...


class GroundedLLM(Protocol):
    def generate(self, question: str, language: Language, evidence: Sequence[Citation]) -> str | None:
        """Return text grounded in numbered evidence, or None to abstain."""
        ...
