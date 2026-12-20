import pytest
from fastapi import HTTPException

from app.evaluate import cases
from app.knowledge import KnowledgeBase
from app.main import chat
from app.schemas import ChatRequest
from app.seed import curated
from app.semantic import MODEL


def test_seed_and_questions(tmp_path):
    db = tmp_path / "seed.sqlite3"
    store = KnowledgeBase(db)
    for _ in range(2):
        store.add_documents(curated())
    docs = KnowledgeBase(db).list_documents()
    assert len(docs) == len(curated()) == 14
    assert all(d.section and d.url.host in {"www.gov.kz", "old.adilet.zan.kz"} for d in docs)
    for lang in ("ru", "kk"):
        ids = {d.id for d in docs if d.language == lang}
        rows = [c for c in cases() if c["language"] == lang]
        assert len({c["question"] for c in rows}) >= 15
        assert any(not c["expected"] for c in rows)
        assert all(set(c["expected"]) <= ids for c in rows)


def test_semantic_failure_keeps_lexical(monkeypatch):
    store = KnowledgeBase()
    store.add_documents(curated())

    def fail(*args):
        raise OSError("diagnostic")

    monkeypatch.setattr(store.semantic, "search", fail)
    question = ChatRequest(question="персональные данные", language="ru")
    assert chat(question, store).citations[0].section
    question.retrieval = "semantic"
    with pytest.raises(HTTPException) as exc:
        chat(question, store)
    assert exc.value.status_code == 503 and "diagnostic" not in exc.value.detail


@pytest.mark.skipif(not (MODEL / "model.onnx").exists(), reason="optional local E5 weights")
def test_real_e5_bilingual_reindex():
    store = KnowledgeBase()
    store.add_documents(curated())
    for lang, question in [("ru", "На каких языках отвечает 111?"),
                           ("kk", "111 қай тілдерде жауап береді?")]:
        request = ChatRequest(question=question, language=lang, retrieval="semantic")
        answer = chat(request, store)
        assert answer.citations[0].document_id == "help-" + lang
        assert answer.citations[0].section
        assert all(c.document_id.endswith(lang) for c in answer.citations)
    store.clear()
    assert chat(request, store).abstained
    store.add_documents(curated())
    for case in cases():
        if not case["expected"]:
            request = ChatRequest(question=case["question"], language=case["language"], retrieval="semantic")
            assert chat(request, store).abstained
