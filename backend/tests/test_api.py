from fastapi.testclient import TestClient
import secrets
import sqlite3

import pytest
from app.main import app, get_knowledge_base
from app.knowledge import KnowledgeBase, CHUNK_SIZE
from app.schemas import SourceDocument

client = TestClient(app)


@pytest.fixture(autouse=True)
def isolated_store(monkeypatch, tmp_path):
    key = secrets.token_hex(32)
    monkeypatch.setenv("AI_EL_INGEST_KEY", key)
    monkeypatch.setitem(client.headers, "X-Ingest-Key", key)
    store = KnowledgeBase(tmp_path / "test.sqlite3")
    monkeypatch.setitem(app.dependency_overrides, get_knowledge_base, lambda: store)
    return store


def make_document(document_id="unit-001", text="Қорғаныс туралы ақпарат. " * 120):
    return SourceDocument(
        id=document_id,
        title="Unit test document",
        publisher="Synthetic test fixture",
        language="kk",
        url="https://example.org/unit-test",
        text=text,
        checked_at="2026-12-13",
        source_type="synthetic",
    )


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_chat_abstains_when_knowledge_base_is_empty():
    response = client.post(
        "/api/v1/chat",
        json={"question": "Қорғаныс туралы ақпарат қайда?", "language": "kk"},
    )
    assert response.status_code == 200
    assert response.json()["abstained"] is True
    assert response.json()["citations"] == []


def test_ingest_then_retrieve_with_citation():
    document = {
        "id": "fixture-ru-001",
        "title": "Тестовый официальный документ",
        "publisher": "Synthetic test fixture",
        "language": "ru",
        "url": "https://example.org/test-document",
        "text": "Защитное предписание является мерой, предусмотренной тестовым учебным материалом. Этот текст синтетический и не является правовой консультацией.",
        "checked_at": "2026-12-13",
        "source_type": "synthetic",
    }
    ingest = client.post("/api/v1/ingest", json={"documents": [document]})
    assert ingest.status_code == 200
    response = client.post(
        "/api/v1/chat",
        json={"question": "Что такое защитное предписание?", "language": "ru"},
    )
    body = response.json()
    assert response.status_code == 200
    assert body["abstained"] is False
    assert body["citations"][0]["document_id"] == "fixture-ru-001"
    assert "синтетический" in body["answer"]


def test_language_isolation():
    document = {
        "id": "fixture-kk-001",
        "title": "Сынақ құжаты",
        "publisher": "Synthetic test fixture",
        "language": "kk",
        "url": "https://example.org/kz",
        "text": "Қорғаныс туралы сынақ ақпараты. Бұл мәтін синтетикалық және заңдық кеңес емес.",
        "checked_at": "2026-12-13",
        "source_type": "synthetic",
    }
    client.post("/api/v1/ingest", json={"documents": [document]})
    response = client.post(
        "/api/v1/chat",
        json={"question": "Қорғаныс туралы ақпарат", "language": "kk"},
    )
    assert response.status_code == 200
    assert response.json()["abstained"] is False


def test_invalid_language_rejected():
    response = client.post(
        "/api/v1/chat",
        json={"question": "Hello there", "language": "en"},
    )
    assert response.status_code == 422


def test_long_document_is_split_into_bounded_chunks():
    knowledge = KnowledgeBase()
    document = make_document(text=("Алматы қаласында қолдау қызметтері туралы ақпарат бар. " * 100))
    count = knowledge.add_documents([document])
    assert count > 1
    assert all(len(chunk.text) <= CHUNK_SIZE for chunk in knowledge._chunks)
    assert knowledge.search("қолдау қызметтері", "kk")


def test_reingestion_replaces_document_instead_of_duplicating():
    knowledge = KnowledgeBase()
    first = make_document(text="Қорғаныс туралы бірінші құжат мәтіні жеткілікті ұзын.")
    second = make_document(text="Қолдау қызметтері туралы екінші құжат мәтіні жеткілікті ұзын.")
    knowledge.add_documents([first])
    knowledge.add_documents([second])
    assert knowledge.document_count == 1
    assert len(knowledge._chunks) == 1
    assert knowledge.search("қолдау қызметтері", "kk")
    assert not knowledge.search("бірінші", "kk")


def test_restart_and_replacement(tmp_path):
    path = tmp_path / "restart.sqlite3"
    store = KnowledgeBase(path)
    store.add_documents([make_document()])
    replacement = make_document(text="Көмек орталығы туралы синтетикалық материал.")
    store.add_documents([replacement])
    reopened = KnowledgeBase(path)
    assert reopened.list_documents() == [replacement]
    assert reopened.search("КӨМЕК", "kk")
    assert not reopened.search("Қорғаныс", "kk")
    assert not reopened.search("Көмек", "ru")


def test_api_reloads_citations(monkeypatch, tmp_path):
    from app import main

    monkeypatch.delitem(app.dependency_overrides, get_knowledge_base)
    monkeypatch.setenv("AI_EL_DB_PATH", str(tmp_path / "api.sqlite3"))
    monkeypatch.setattr(main, "_database", None)
    doc = make_document().model_dump(mode="json")
    assert client.post("/api/v1/ingest", json={"documents": [doc]}).status_code == 200
    main._database = None
    assert client.get("/api/v1/sources").json()["count"] == 1
    body = client.post("/api/v1/chat", json={"language": "kk", "question": "Қорғаныс"}).json()
    assert body["language"] == "kk" and "Қорғаныс" in body["answer"]
    assert body["citations"][0]["url"] == doc["url"]


def test_ingestion_access(monkeypatch, isolated_store):
    data = {"documents": [make_document().model_dump(mode="json")]}
    with TestClient(app) as anonymous:
        assert anonymous.post("/api/v1/ingest", json=data).status_code == 401
        anonymous.headers["X-Ingest-Key"] = secrets.token_hex(16)
        assert anonymous.post("/api/v1/ingest", json=data).status_code == 401
    monkeypatch.delenv("AI_EL_INGEST_KEY")
    assert client.post("/api/v1/ingest", json=data).status_code == 503
    assert isolated_store.document_count == 0


def test_invalid_batch_is_atomic(isolated_store):
    doc = make_document().model_dump(mode="json")
    invalid = dict(doc, id="empty", text="!" * 40)
    response = client.post("/api/v1/ingest", json={"documents": [doc, invalid]})
    assert response.status_code == 422
    assert isolated_store.document_count == 0


def test_failed_write(monkeypatch, isolated_store):
    def fail(*args):
        raise sqlite3.OperationalError("internal diagnostic")

    monkeypatch.setattr(sqlite3, "connect", fail)
    doc = make_document().model_dump(mode="json")
    response = client.post("/api/v1/ingest", json={"documents": [doc]})
    assert response.status_code == 503
    assert "internal diagnostic" not in response.text
    assert isolated_store.document_count == 0


@pytest.mark.parametrize("separator", ["", " ", ". "])
def test_chunk_coverage(separator):
    from app.knowledge import CHUNK_OVERLAP, _split_long_paragraph

    text = separator.join(f"слово{i}" for i in range(1200))
    chunks = _split_long_paragraph(text)
    assert all(0 < len(c) <= CHUNK_SIZE for c in chunks)
    assert chunks[0] + "".join(c[CHUNK_OVERLAP:] for c in chunks[1:]) == text


def test_weak_match_abstains_and_duplicate_excerpts_collapse(isolated_store):
    isolated_store.add_documents([make_document(text="Қорғаныс туралы сынақ мәтіні.\n\n" * 2)])
    assert len(isolated_store.search("Қорғаныс", "kk")) == 1
    for question in ("қайда және қалай", "сынақ ғарыш кемесі"):
        body = client.post("/api/v1/chat", json={"language": "kk", "question": question}).json()
        assert body["abstained"] and not body["citations"]
