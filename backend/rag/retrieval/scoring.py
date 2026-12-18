"""Score a chunk by the customer's own words, then by synonyms."""

from backend.rag.text_norm import expand_query_tokens, tokens


def coverage(query: str, text: str) -> tuple[float, float]:
    own = tokens(query)
    text_tokens = set(tokens(text))
    expanded = [token for token in expand_query_tokens(query) if token not in set(own)]
    direct = sum(token in text_tokens for token in own) / len(own) if own else 0.0
    synonym = sum(token in text_tokens for token in expanded) / len(expanded) if expanded else 0.0
    blended = min(1.0, direct + 0.35 * synonym)
    return direct, blended
