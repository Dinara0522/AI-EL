"""Offline retrieval diagnostic on the fixed corpus. No generated-answer grading."""
import json
from pathlib import Path

from .knowledge import KnowledgeBase
from .main import chat
from .schemas import ChatRequest
from .seed import curated


def cases():
    path = Path(__file__).resolve().parents[2] / "evaluation" / "questions.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf8").splitlines()]


if __name__ == "__main__":
    store = KnowledgeBase()
    store.add_documents(curated())
    for mode in ("lexical", "semantic"):
        hits = total = safe = unsupported = 0
        for i, case in enumerate(cases(), 1):
            request = ChatRequest(question=case["question"], language=case["language"], retrieval=mode)
            response = chat(request, store)
            actual = {c.document_id for c in response.citations}
            expected = set(case["expected"])
            if expected:
                total += 1
                hits += expected <= actual
            else:
                unsupported += 1
                safe += response.abstained
            if actual != expected:
                print(mode, i, "missing", sorted(expected - actual), "extra", sorted(actual - expected))
        print(mode, "all expected IDs retrieved", hits, "/", total, "abstentions", safe, "/", unsupported)
