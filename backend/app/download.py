"""Explicit download only. Never called by the API."""
import hashlib
from urllib.request import urlretrieve

from .semantic import MODEL

BASE = "https://huggingface.co/Xenova/multilingual-e5-small/resolve/761b726dd34fb83930e26aab4e9ac3899aa1fa78/"
FILES = {
    "model.onnx": ("onnx/model_quantized.onnx", "f80102d3f2a1229f387d3c81909990d8945513e347b0eab049f7de3c6f98c193"),
    "tokenizer.json": ("tokenizer.json", "0b44a9d7b51c3c62626640cda0e2c2f70fdacdc25bbbd68038369d14ebdf4c39"),
}


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


if __name__ == "__main__":
    MODEL.mkdir(parents=True, exist_ok=True)
    for name, (remote, checksum) in FILES.items():
        path = MODEL / name
        if path.exists() and digest(path) == checksum:
            continue
        temp = path.with_suffix(".part")
        urlretrieve(BASE + remote, temp)
        if digest(temp) != checksum:
            raise ValueError("Unexpected model checksum")
        temp.replace(path)
