
import pytest

from tests.evaluation.metrics.retrieval_metrics import (
    recall_at_k,
    precision_at_k,
    reciprocal_rank,
    dcg_at_k,
    ndcg_at_k,
)


def test_recall_at_k():
    retrieved = ["doc-1", "doc-2", "doc-3"]
    relevant = {"doc-1", "doc-3", "doc-4"}

    assert recall_at_k(retrieved, relevant, 2) == pytest.approx(1 / 3)


def test_precision_at_k():
    retrieved = ["doc-1", "doc-2", "doc-3"]
    relevant = {"doc-1", "doc-3"}

    assert precision_at_k(retrieved, relevant, 3) == pytest.approx(2 / 3)


def test_precision_counts_missing_results():
    retrieved = ["doc-1"]
    relevant = {"doc-1", "doc-2"}

    assert precision_at_k(retrieved, relevant, 3) == pytest.approx(1 / 3)


def test_reciprocal_rank():
    retrieved = ["doc-1", "doc-2", "doc-3"]
    relevant = {"doc-3"}

    assert reciprocal_rank(retrieved, relevant) == pytest.approx(1 / 3)


def test_reciprocal_rank_without_relevant_document():
    retrieved = ["doc-1", "doc-2"]

    assert reciprocal_rank(retrieved, {"doc-3"}) == 0.0


def test_dcg_at_k():
    retrieved = ["doc-1", "doc-2"]
    scores = {"doc-1": 3, "doc-2": 2}

    expected = 7 + 3 / 1.584962500721156

    assert dcg_at_k(retrieved, scores, 2) == pytest.approx(expected)


def test_ndcg_perfect_ranking():
    retrieved = ["doc-1", "doc-2", "doc-3"]
    scores = {
        "doc-1": 3,
        "doc-2": 2,
        "doc-3": 1,
    }

    assert ndcg_at_k(retrieved, scores, 3) == pytest.approx(1.0)


def test_ndcg_bad_ranking():
    retrieved = ["doc-3", "doc-2", "doc-1"]
    scores = {
        "doc-1": 3,
        "doc-2": 2,
        "doc-3": 1,
    }

    assert 0 < ndcg_at_k(retrieved, scores, 3) < 1


@pytest.mark.parametrize("k", [0, -1])
def test_invalid_k(k):
    with pytest.raises(ValueError):
        recall_at_k(["doc-1"], {"doc-1"}, k)


def test_empty_relevant_documents():
    assert recall_at_k(["doc-1"], set(), 3) == 0.0
    assert reciprocal_rank(["doc-1"], set()) == 0.0
