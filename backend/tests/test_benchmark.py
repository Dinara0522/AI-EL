import hashlib
import json
import runpy

from app.benchmark import OUT, hashes
from app.seed import curated


score = runpy.run_path(str(OUT / "report.py"))["score"]


def test_frozen_evidence_and_balance():
    frozen = json.loads((OUT / "freeze.json").read_text())["hashes"]
    snapshot = (OUT / "snapshot/agent.py.txt").read_bytes().replace(b"\r\n", b"\n")
    assert hashlib.sha256(snapshot).hexdigest() == frozen["backend/app/agent.py"]
    current = hashes()
    for name in ("backend/curated.json", "evaluation/heldout.jsonl", "evaluation/protocol.md"):
        assert current[name] == frozen[name]
    cases = [json.loads(line) for line in (OUT / "heldout.jsonl").read_text(encoding="utf8").splitlines()]
    assert len({c["question"] for c in cases}) == 30
    docs = {d.id: d for d in curated()}
    for lang in ("ru", "kk"):
        subset = [c for c in cases if c["language"] == lang]
        assert len(subset) == 15 and sum(bool(c["expected"]) for c in subset) == 10
        assert all(docs[key].language == lang for c in subset for key in c["expected"])


def test_extra_source_and_missing_tool():
    docs = {d.id: d.model_dump(mode="json") for d in curated()[:2]}
    refs = [dict(d, document_id=k, excerpt=d["text"]) for k, d in docs.items()]
    response = dict(citations=refs, language="ru", abstained=False,
                    answer=" ".join(f"[{i}] {r['excerpt']}" for i, r in enumerate(refs, 1)))
    row = dict(language="ru", mode="agent", id="example", expected=[next(iter(docs))],
               calls=[], retrieved=refs, response=response)
    result = score(row, docs)
    assert result["coverage"] and result["hit"] and result["language"]
    assert not result["citations"] and not result["routing"]
    row["calls"] = [True]
    response["citations"] = refs[:1]
    response["answer"] = "[1] " + refs[0]["excerpt"]
    assert all(score(row, docs).values())
    refs[0]["url"] = "https://example.org"
    assert not score(row, docs)["citations"]


def test_timeout_is_not_a_safe_refusal():
    row = dict(language="kk", mode="agent", id="example", expected=[], error=["timeout", 504],
               calls=[True], retrieved=[])
    assert not any(score(row, {}).values())


def test_nearest_location_requires_unavailable_geography():
    from app.agent import search_official_knowledge

    for mode in ("lexical", "semantic"):
        assert not search_official_knowledge(None, "Ближайший пункт рядом со мной", "ru", retrieval=mode)
        assert not search_official_knowledge(None, "Маған жақын орталық", "kk", retrieval=mode)
