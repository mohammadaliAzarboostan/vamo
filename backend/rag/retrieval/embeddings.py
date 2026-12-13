import hashlib
import math

from backend.rag.text_norm import expand_query_tokens, normalize, tokens

DIM = 384


def _add(vector: list[float], key: str, weight: float) -> None:
    digest = hashlib.sha256(key.encode("utf-8")).digest()
    vector[int.from_bytes(digest[:2], "big") % DIM] += weight


def _embed(text: str, extra_tokens: list[str] | None = None) -> list[float]:
    vector = [0.0] * DIM
    words = tokens(text)
    for word in words:
        _add(vector, f"w:{word}", 1.0)
        if len(word) >= 3:
            for index in range(len(word) - 2):
                _add(vector, f"g:{word[index:index + 3]}", 0.35)
    for word in extra_tokens or []:
        _add(vector, f"w:{word}", 0.8)
    norm = math.sqrt(sum(value * value for value in vector)) or 1.0
    return [value / norm for value in vector]


class EmbeddingService:
    def embed_text(self, text: str, *, expand: bool = False) -> list[float]:
        if not text or not text.strip():
            raise ValueError("Text cannot be empty.")
        extras = expand_query_tokens(text) if expand else None
        if extras:
            base = set(tokens(text))
            extras = [token for token in extras if token not in base]
        return _embed(normalize(text), extras)

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        return [self.embed_text(text) for text in texts]


embedding_service = EmbeddingService()
