"""Run from backend with python -m app.seed while the API is stopped."""
from pathlib import Path

from .schemas import IngestRequest


def curated():
    path = Path(__file__).resolve().parents[1] / "curated.json"
    return IngestRequest.model_validate_json(path.read_bytes()).documents


if __name__ == "__main__":
    from .main import get_knowledge_base

    print("Indexed chunks", get_knowledge_base().add_documents(curated()))
