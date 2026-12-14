import pytest

from backend.rag.retrieval.embeddings import DIM, EmbeddingService


def test_embedding_has_a_fixed_length_and_unit_norm():
    vector = EmbeddingService().embed_text("ساعت کاری مطب")
    assert len(vector) == DIM
    norm = sum(value * value for value in vector) ** 0.5
    assert abs(norm - 1.0) < 1e-6


def test_empty_text_is_rejected():
    with pytest.raises(ValueError):
        EmbeddingService().embed_text("  ")


@pytest.mark.skip(reason="دانشجو: دو جمله با واژه مشترک باید شباهتشان از دو جمله بی‌ربط بیشتر باشد")
def test_related_sentences_are_closer_than_unrelated_ones():
    service = EmbeddingService()
    hours = service.embed_text("ساعت کاری از نه تا هجده است")
    question = service.embed_text("ساعت کاری چیست", expand=True)
    price = service.embed_text("قیمت پارچه متری چقدر است")

    def cosine(left, right):
        return sum(a * b for a, b in zip(left, right))

    assert cosine(hours, question) > cosine(hours, price)
