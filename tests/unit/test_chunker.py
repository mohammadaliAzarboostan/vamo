import pytest

from backend.rag.ingestion.chunker import TextChunker


def test_empty_text_returns_no_chunks():
    assert TextChunker(chunk_size=40, chunk_overlap=8).split_text("   ") == []


def test_overlap_must_be_smaller_than_chunk_size():
    with pytest.raises(ValueError):
        TextChunker(chunk_size=20, chunk_overlap=20)


@pytest.mark.skip(reason="دانشجو: متن بلندتر از chunk_size را چند تکه کن و مطمئن شو آخر متن حذف نشده")
def test_long_text_keeps_the_ending():
    text = "کلمه " * 80
    chunks = TextChunker(chunk_size=40, chunk_overlap=8).split_text(text)
    assert len(chunks) > 1
    assert chunks[-1].strip().endswith("کلمه")
