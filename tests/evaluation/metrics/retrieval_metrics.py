from collections.abc import Sequence
import math

def recall_at_k(
        retrieved_ids: Sequence[str],
        relevant_ids: set[str],
        k: int
) -> float:
    if k <= 0:
        raise ValueError("k must be greater than Zero")
    if not relevant_ids:
        return 0.0
    
    retrieved = set(retrieved_ids[:k])
    return len(retrieved & relevant_ids) / len(relevant_ids)

def precision_at_k(
        retrieved_ids: Sequence[str],
        relevant_ids: set[str],
        k: int
) -> float:
    if k <= 0:
        raise ValueError("k must be greater than zero")

    top_k = retrieved_ids[:k]

    if not top_k:
        return 0.0

    hits = sum(1 for doc_id in top_k if doc_id in relevant_ids)
    return hits / k

def reciprocal_rank(
    retrieved_ids: Sequence[str],
    relevant_ids: set[str],
) -> float:
    if not relevant_ids:
        return 0.0

    for rank , doc_id in enumerate(retrieved_ids, start=1):
        if doc_id in retrieved_ids:
            return 1.0 / rank

    return 0.0

def dcg_at_k(
        retrieved_ids: Sequence[str],
        relevance_scores : dict[str , int],
        k: int 
) -> float:
    if k <=0:
        raise ValueError("k must be greater than zero")

    score = 0.0

    for rank , doc_id in enumerate(retrieved_ids[:k], start=1):
        relevance = relevance_scores.get(doc_id, 0)

        if relevance < 0:
            raise ValueError("relevance scores can't be negative")

        score += (2**relevance -1 )/ math.log2(rank + 1)

    return score

def ndcg_at_k(
    retrieved_ids: Sequence[str],
    relevance_scores: dict[str, int],
    k: int,
) -> float:
    if k <= 0:
        raise ValueError("k must be greater than zero")

    actual_dcg = dcg_at_k(retrieved_ids, relevance_scores, k)

    ideal_scores = sorted(
        relevance_scores.values(),
        reverse=True,
    )[:k]

    ideal_dcg = sum(
        (2**score - 1) / math.log2(rank + 1)
        for rank, score in enumerate(ideal_scores, start=1)
    )

    if ideal_dcg == 0:
        return 0.0

    return actual_dcg / ideal_dcg