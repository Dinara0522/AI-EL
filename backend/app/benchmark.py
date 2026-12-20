"""Offline single-process benchmark. Observe real calls without substituting responses."""
import hashlib
import json
import os
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter

from . import grounded, main
from .knowledge import KnowledgeBase
from .local_llm import LocalLLM
from .schemas import ChatRequest
from .seed import curated

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "evaluation"
FILES = ["evaluation/heldout.jsonl", "backend/curated.json", "evaluation/protocol.md",
         *[p.relative_to(ROOT).as_posix() for p in sorted((ROOT / "backend/app").glob("*.py"))]]


def hashes():
    return {name: hashlib.sha256((ROOT / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
            for name in FILES}


def run(mode, cases, stream):
    owner = grounded if mode == "agent" else main
    original = owner.search_official_knowledge
    store = KnowledgeBase()
    store.add_documents(curated())
    model = LocalLLM()

    def observe(db, question, language, limit, method):
        calls.append(question == case["question"] and language == case["language"]
                     and limit == 4 and method == ("semantic" if mode == "agent" else mode))
        rows = original(db, question, language, limit, method)
        retrieved.extend(rows)
        return rows

    owner.search_official_knowledge = observe
    try:
        for case in cases:
            calls, retrieved = [], []
            item = dict(case, mode=mode, calls=calls, retrieved=retrieved)
            data = dict(question=case["question"], language=case["language"])
            start = perf_counter()
            try:
                if mode == "agent":
                    result = grounded.run_agent(grounded.AgentRequest(**data), store, model)
                else:
                    result = main.chat(ChatRequest(**data, retrieval=mode), store)
                item["response"] = result.model_dump(mode="json")
            except Exception as exc:
                item["error"] = [type(exc).__name__, getattr(exc, "status_code", None)]
            item["ms"] = round((perf_counter()-start)*1000, 4)
            print(json.dumps(item, ensure_ascii=False), file=stream, flush=True)
            print(mode, case["id"], item.get("error", "ok"), item["ms"], flush=True)
    finally:
        owner.search_official_knowledge = original


if __name__ == "__main__":
    frozen = OUT / "freeze.json"
    cases = [json.loads(s) for s in (OUT / "heldout.jsonl").read_text(encoding="utf8").splitlines()]
    if sys.argv[1:] == ["freeze"]:
        assert len({c["id"] for c in cases}) == len(cases) == 30
        for lang in ("ru", "kk"):
            ids = {d.id for d in curated() if d.language == lang}
            subset = [c for c in cases if c["language"] == lang]
            assert len(subset) == 15 and all(set(c["expected"]) <= ids for c in subset)
        with frozen.open("x") as f:
            json.dump(dict(time=datetime.now(timezone.utc).isoformat(), hashes=hashes()), f, indent=2)
    else:
        if hashes() != json.loads(frozen.read_text())["hashes"]:
            raise SystemExit("Snapshot changed")
        path = OUT / (sys.argv[1] if len(sys.argv) > 1 else "raw.jsonl")
        with path.open("x", encoding="utf8") as stream:
            print(datetime.now(timezone.utc), platform.python_version(), os.getenv("AI_EL_LLM_MODEL"))
            for mode in ("lexical", "semantic", "agent"):
                run(mode, cases, stream)
