import hashlib
import math

DIM = 384


def _embed(text: str) -> list[float]:
    vector = [0.0] * DIM
    words = text.lower().split()
    if not words:
        return vector
    for word in words:
        digest = hashlib.sha256(word.encode("utf-8")).digest()
        vector[int.from_bytes(digest[:2], "big") % DIM] += 1
    norm = math.sqrt(sum(value * value for value in vector)) or 1
    return [value / norm for value in vector]


class EmbeddingService:
    def embed_text(self, text: str) -> list[float]:
        if not text or not text.strip():
            raise ValueError("Text cannot be empty.")
        return _embed(text)

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        return [self.embed_text(text) for text in texts if text.strip()]


embedding_service = EmbeddingService()
