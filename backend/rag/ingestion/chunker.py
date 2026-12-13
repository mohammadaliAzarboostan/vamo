import re

from backend.core.config import settings

_SENTENCE_SPLIT = re.compile(r"\n+|(?<=[.!?؟؛])\s+")


class TextChunker:
    def __init__(
        self,
        chunk_size: int = settings.CHUNK_SIZE,
        chunk_overlap: int = settings.CHUNK_OVERLAP,
    ):
        if chunk_size <= 0:
            raise ValueError("chunk_size must be positive")
        if chunk_overlap < 0:
            raise ValueError("chunk_overlap cannot be negative")
        if chunk_overlap >= chunk_size:
            raise ValueError("chunk_overlap must be smaller than chunk_size")
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def _hard_split(self, text: str) -> list[str]:
        chunks = []
        start = 0
        text_length = len(text)
        while start < text_length:
            end = min(start + self.chunk_size, text_length)
            if end < text_length:
                split_position = text.rfind(" ", start, end)
                if split_position > start:
                    end = split_position
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
            if end >= text_length:
                break
            next_start = end - self.chunk_overlap
            if next_start <= start:
                next_start = end
            else:
                space = text.find(" ", next_start, end)
                if space != -1:
                    next_start = space + 1
            start = next_start
        return chunks

    def split_text(self, text: str) -> list[str]:
        text = text.strip()
        if not text:
            return []

        parts = [part.strip() for part in _SENTENCE_SPLIT.split(text) if part.strip()]
        if not parts:
            return []

        chunks: list[str] = []
        current = ""
        for part in parts:
            if len(part) > self.chunk_size:
                if current:
                    chunks.append(current)
                    current = ""
                chunks.extend(self._hard_split(part))
                continue
            candidate = f"{current}\n{part}".strip() if current else part
            if len(candidate) <= self.chunk_size:
                current = candidate
                continue
            chunks.append(current)
            tail = ""
            if self.chunk_overlap:
                raw = current[-self.chunk_overlap:]
                space = raw.find(" ")
                tail = (raw[space + 1:] if space != -1 else raw).strip()
            current = f"{tail}\n{part}".strip() if tail else part
        if current:
            chunks.append(current)
        return chunks


chunker = TextChunker()
