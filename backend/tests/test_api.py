from fastapi.testclient import TestClient
from app.main import app, knowledge_base
from app.knowledge import KnowledgeBase, CHUNK_SIZE
from app.schemas import SourceDocument

client = TestClient(app)


def setup_function():
    knowledge_base.clear()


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
    assert not knowledge.search("бірінші құжат", "kk")
