"""Local E5 with exact cosine search over one immutable chunk snapshot."""
import re
from pathlib import Path
from threading import Lock

MODEL = Path(__file__).resolve().parents[1] / ".models" / "e5"
MIN_SCORE = {"ru": 0.82, "kk": 0.795}


class E5:
    def __init__(self):
        import onnxruntime as ort
        from tokenizers import Tokenizer

        self.tokenizer = Tokenizer.from_file(str(MODEL / "tokenizer.json")).compile()
        self.session = ort.InferenceSession(str(MODEL / "model.onnx"), providers=["CPUExecutionProvider"])

    def _encode(self, text):
        import numpy as np

        tokens = self.tokenizer.encode(text)
        ids = tokens.ids
        if len(ids) > 512:
            ids = ids[:511] + ids[-1:]
        inputs = {"input_ids": ids, "attention_mask": [1] * len(ids),
                  "token_type_ids": [0] * len(ids)}
        feed = {i.name: np.asarray([inputs[i.name]], dtype=np.int64) for i in self.session.get_inputs()}
        # Single unpadded sequence, including E5 special tokens.
        vector = self.session.run(None, feed)[0][0].mean(axis=0)
        return vector / max(float(np.linalg.norm(vector)), 1e-12)

    def embed(self, texts, language):
        return [self._encode("passage: " + text) for text in texts]

    def query(self, text):
        return self._encode("query: " + text)


class SemanticIndex:
    def __init__(self):
        self.lock = Lock()
        self.encoder = None
        self.snapshot = None
        self.matrices = {}

    def search(self, chunks, query, language, top_k):
        import numpy as np

        with self.lock:
            if chunks is not self.snapshot:
                self.matrices.clear()
                self.snapshot = chunks
            if language not in self.matrices:
                rows = [c for c in chunks if c.document.language == language]
                if not rows:
                    return []
                if self.encoder is None:
                    self.encoder = E5()
                matrix = np.stack(self.encoder.embed([c.text for c in rows], language))
                self.matrices[language] = rows, matrix
            rows, matrix = self.matrices[language]
            scores = matrix @ self.encoder.query(query)
        results = []
        seen = set()
        # Avoid substituting a different service when a number is explicit.
        numbers = set(re.findall(r"\b\d{3}\b", query))
        covered = set()
        for i in np.argsort(-scores):
            score = float(scores[i])
            if not np.isfinite(score) or score < MIN_SCORE[language]:
                continue
            if numbers and not numbers.intersection(rows[i].tokens):
                continue
            if not numbers and score < scores.max() - 0.015:
                continue
            key = (rows[i].document.id, rows[i].text)
            if key not in seen:
                seen.add(key)
                covered.update(numbers.intersection(rows[i].tokens))
                results.append((rows[i], score))
                if len(results) == top_k:
                    break
        return results if covered == numbers else []
