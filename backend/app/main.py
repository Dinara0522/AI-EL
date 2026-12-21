import os
import secrets
import sqlite3
from pathlib import Path
from threading import Lock

from fastapi import Depends, FastAPI, HTTPException, Security, Request
from fastapi.security import APIKeyHeader
from .agent import search_official_knowledge
from .knowledge import KnowledgeBase
from .grounded import AgentRequest, run_agent, verified, general_help
from .local_llm import LocalLLM
from .safety import DANGER, emergency, normalize, outside_scope, required_sources, enough_context
from .schemas import ChatRequest, ChatResponse, Citation, IngestRequest

app = FastAPI(
    title="AI-EL API",
    description="Bilingual, source-grounded safety information prototype for Kazakhstan.",
    version="0.1.0",
)

_database = None
_init_lock = Lock()
_key_header = APIKeyHeader(name="X-Ingest-Key", auto_error=False)


def require_ingest_key(key: str | None = Security(_key_header)):
    expected = os.getenv("AI_EL_INGEST_KEY", "").strip()
    if not expected:
        raise HTTPException(503, "Ingestion disabled")
    if not key or not secrets.compare_digest(key.encode(), expected.encode()):
        raise HTTPException(401, "Invalid ingestion credentials")


def get_knowledge_base(request: Request = None) -> KnowledgeBase | None:
    if request is not None and getattr(request.state, "urgent", False):
        return None
    global _database
    with _init_lock:
        if _database is None:
            path = Path(os.getenv("AI_EL_DB_PATH") or Path(__file__).resolve().parents[1] / "knowledge.sqlite3")
            try:
                _database = KnowledgeBase(path)
            except (sqlite3.Error, ValueError):
                raise HTTPException(503, "Knowledge storage unavailable") from None
        return _database


MIN_RETRIEVAL_SCORE = 0.12

@app.get("/health")
def health(knowledge_base: KnowledgeBase = Depends(get_knowledge_base)):
    return {"status": "ok", "service": "ai-el-api", "indexed_documents": knowledge_base.document_count}

@app.post("/api/v1/ingest", dependencies=[Depends(require_ingest_key)])
def ingest(payload: IngestRequest, knowledge_base: KnowledgeBase = Depends(get_knowledge_base)):
    try:
        count = knowledge_base.add_documents(payload.documents)
    except sqlite3.Error:
        raise HTTPException(503, "Knowledge storage unavailable") from None
    except ValueError as exc:
        raise HTTPException(status_code=422, detail="Could not ingest supplied documents") from exc
    return {"status": "ok", "documents_received": len(payload.documents), "chunks_added": count,
            "indexed_documents": knowledge_base.document_count}

@app.get("/api/v1/sources")
def sources(knowledge_base: KnowledgeBase = Depends(get_knowledge_base)):
    documents = knowledge_base.list_documents()
    return {
        "count": len(documents),
        "items": [
            {"id": doc.id, "title": doc.title, "publisher": doc.publisher,
             "language": doc.language, "url": str(doc.url), "checked_at": doc.checked_at,
             "section": doc.section, "source_type": doc.source_type}
            for doc in documents
        ],
    }

def retrieve(store, payload):
    try:
        return search_official_knowledge(store, payload.question, payload.language,
                                         payload.top_k, payload.retrieval)
    except Exception:
        if payload.retrieval == "semantic":
            raise HTTPException(503, "Semantic search unavailable") from None
        raise


@app.post("/api/v1/agent/search")
def agent_search(payload: ChatRequest, knowledge_base: KnowledgeBase = Depends(get_knowledge_base)):
    results = retrieve(knowledge_base, payload)
    return {"tool": "search_official_knowledge", "results": results}

def mark_urgent(request: Request, payload: ChatRequest):
    request.state.urgent = bool(DANGER.search(normalize(payload.question)))


@app.post("/api/v1/chat", response_model=ChatResponse, dependencies=[Depends(mark_urgent)])
def chat(payload: ChatRequest, knowledge_base: KnowledgeBase = Depends(get_knowledge_base)):
    immediate = emergency(payload)
    if immediate:
        return immediate
    navigation = general_help(payload, knowledge_base)
    if navigation:
        return navigation
    text = normalize(payload.question)
    results = [] if outside_scope(text) else retrieve(knowledge_base, payload)
    supported = [r for r in results if r["score"] >= MIN_RETRIEVAL_SCORE]
    if any(r["source_type"] == "official_summary" for r in supported):
        required = required_sources(text, payload.language)
        valid = verified(supported, payload.language)
        if not enough_context(text, required) or not required <= valid.keys():
            supported = []
        else:
            supported = [r for r in supported if r["document_id"] in required
                         and valid.get(r["document_id"]) == r["excerpt"]]
    if not supported:
        fallback = (
            "Ақпарат ресми дереккөздер базасынан табылмады. Нақты жауап беру үшін ресми дереккөзді тексеріңіз."
            if payload.language == "kk"
            else "В базе официальных источников не найдено достаточных подтверждений. Проверьте информацию в первоисточнике."
        )
        return ChatResponse(answer=fallback, language=payload.language, abstained=True,
                            citations=[], retrieved_count=len(results))
    citations = [
        Citation(section=r["section"], source_type=r["source_type"],
                 document_id=r["document_id"], title=r["title"], publisher=r["publisher"],
                 url=r["url"], checked_at=r["checked_at"], excerpt=r["excerpt"])
        for r in supported
    ]
    # Conservative extractive response: do not invent synthesis before an LLM provider is configured.
    lead = (
        "Табылған ресми дереккөздердегі тиісті үзінділер:"
        if payload.language == "kk"
        else "Найдены следующие фрагменты официальных источников:"
    )
    if any(r["source_type"] == "official_summary" for r in supported):
        lead = ("Дереккөздердің қысқаша мазмұны:" if payload.language == "kk"
                else "Краткое изложение по источникам:")
    answer = lead + "\n\n" + "\n\n".join(
        f"[{i + 1}] {item['excerpt']}" for i, item in enumerate(supported)
    )
    return ChatResponse(answer=answer, language=payload.language, abstained=False,
                        citations=citations, retrieved_count=len(results))

def mark_agent_urgent(request: Request, payload: AgentRequest):
    mark_urgent(request, payload)


@app.post("/api/v1/agent/chat", response_model=ChatResponse, dependencies=[Depends(mark_agent_urgent)])
def agent_chat(payload: AgentRequest, knowledge_base: KnowledgeBase = Depends(get_knowledge_base)):
    return run_agent(payload, knowledge_base, LocalLLM())


@app.get("/")
def root():
    return {"name": "AI-EL", "docs": "/docs", "health": "/health"}
