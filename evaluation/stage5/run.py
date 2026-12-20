"""Run from backend, one fresh Python process per version."""
import hashlib
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1] / "backend"


def digest(path):
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def run(version):
    with TemporaryDirectory() as folder:
        root = BASE
        if version == "before":
            root = Path(folder) / "backend"
            with ZipFile(HERE.parent / "snapshot/stage4.zip") as archive:
                archive.extractall(folder)
        sys.path.insert(0, str(root))
        from app import benchmark, semantic
        semantic.MODEL = BASE / ".models/e5"
        if version == "before":
            assert benchmark.hashes() == json.loads((benchmark.OUT / "freeze.json").read_text())["hashes"]
        cases = [json.loads(line) for line in (HERE / "questions.jsonl").read_text(encoding="utf8").splitlines()]
        with (HERE / (version + ".jsonl")).open("x", encoding="utf8") as stream:
            benchmark.run("agent", cases, stream)


if __name__ == "__main__":
    version = sys.argv[1]
    files = ["questions.jsonl", "protocol.md", "run.py", "../snapshot/stage4.zip", "../../backend/curated.json"]
    manifest = HERE / "lock.json"
    state = {name: digest(HERE / name) for name in files}
    if version == "freeze":
        with manifest.open("x") as stream:
            json.dump(state, stream, indent=2)
    elif version in ("before", "after"):
        if json.loads(manifest.read_text()) != state:
            raise SystemExit("Input changes detected")
        run(version)
