from pydantic import BaseModel, Field, HttpUrl
from typing import Literal

Language = Literal["kk", "ru"]

class SourceDocument(BaseModel):
    section: str | None = None
    id: str = Field(min_length=1, max_length=120)
    title: str = Field(min_length=1, max_length=300)
    publisher: str = Field(min_length=1, max_length=200)
    language: Language
    url: HttpUrl
    text: str = Field(min_length=20, max_length=100_000)
    checked_at: str = Field(min_length=10, max_length=40)
    source_type: str = Field(default="official", max_length=40)

class ChatRequest(BaseModel):
    retrieval: Literal["lexical", "semantic"] = "lexical"
    question: str = Field(min_length=3, max_length=2_000)
    language: Language
    top_k: int = Field(default=4, ge=1, le=10)

class Citation(BaseModel):
    section: str | None = None
    source_type: str = "official"
    document_id: str
    title: str
    publisher: str
    url: str
    checked_at: str
    excerpt: str

class ChatResponse(BaseModel):
    answer: str
    language: Language
    abstained: bool
    citations: list[Citation]
    retrieved_count: int
    mode: str = "extractive_rag"

class IngestRequest(BaseModel):
    documents: list[SourceDocument] = Field(min_length=1, max_length=100)
