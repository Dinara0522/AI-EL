from fastapi import FastAPI, HTTPException
from .agent import search_official_knowledge
from .knowledge import KnowledgeBase
from .schemas import ChatRequest, ChatResponse, Citation, IngestRequest

app = FastAPI(
    title="AI-EL API",
    description="Bilingual, source-grounded safety information prototype for Kazakhstan.",
    version="0.1.0",
)
knowledge_base = KnowledgeBase()
MIN_RETRIEVAL_SCORE = 0.12

@app.get("/health")
def health():
    return {"status": "ok", "service": "ai-el-api", "indexed_documents": knowledge_base.document_count}

@app.post("/api/v1/ingest")
def ingest(payload: IngestRequest):
    try:
        count = knowledge_base.add_documents(payload.documents)
    except Exception as exc:
        raise HTTPException(status_code=422, detail="Could not ingest supplied documents") from exc
    return {"status": "ok", "documents_received": len(payload.documents), "chunks_added": count,
            "indexed_documents": knowledge_base.document_count}

@app.get("/api/v1/sources")
def sources():
    return {
        "count": knowledge_base.document_count,
        "items": [
            {"id": doc.id, "title": doc.title, "publisher": doc.publisher,
             "language": doc.language, "url": str(doc.url), "checked_at": doc.checked_at,
             "source_type": doc.source_type}
            for doc in knowledge_base.list_documents()
        ],
    }

@app.post("/api/v1/agent/search")
def agent_search(payload: ChatRequest):
    results = search_official_knowledge(knowledge_base, payload.question, payload.language, payload.top_k)
    return {"tool": "search_official_knowledge", "results": results}

@app.post("/api/v1/chat", response_model=ChatResponse)
def chat(payload: ChatRequest):
    results = search_official_knowledge(knowledge_base, payload.question, payload.language, payload.top_k)
    supported = [r for r in results if r["score"] >= MIN_RETRIEVAL_SCORE]
    if not supported:
        fallback = (
            "Ақпарат ресми дереккөздер базасынан табылмады. Нақты жауап беру үшін ресми дереккөзді тексеріңіз."
            if payload.language == "kk"
            else "В базе официальных источников не найдено достаточных подтверждений. Проверьте информацию в первоисточнике."
        )
        return ChatResponse(answer=fallback, language=payload.language, abstained=True,
                            citations=[], retrieved_count=len(results))
    citations = [
        Citation(document_id=r["document_id"], title=r["title"], publisher=r["publisher"],
                 url=r["url"], checked_at=r["checked_at"], excerpt=r["excerpt"])
        for r in supported
    ]
    # Conservative extractive response: do not invent synthesis before an LLM provider is configured.
    lead = (
        "Табылған ресми дереккөздердегі тиісті үзінділер:"
        if payload.language == "kk"
        else "Найдены следующие фрагменты официальных источников:"
    )
    answer = lead + "\n\n" + "\n\n".join(
        f"[{i + 1}] {item['excerpt']}" for i, item in enumerate(supported)
    )
    return ChatResponse(answer=answer, language=payload.language, abstained=False,
                        citations=citations, retrieved_count=len(results))

@app.get("/")
def root():
    return {"name": "AI-EL", "docs": "/docs", "health": "/health"}
