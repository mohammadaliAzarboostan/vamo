"""Keep customer answers inside the retrieved knowledge."""

import re

from backend.rag.text_norm import normalize, tokens

ABSTAIN = "این را در دانش همین کسب‌وکار پیدا نکردم."

_PRICE_WORDS = {"قیمت", "هزینه", "تعرفه", "تومان", "فی"}
_NUMBERS = re.compile(r"\d+")
_LABELS = {
    "identity": "معرفی",
    "location": "محدوده",
    "hours": "ساعت کاری",
    "offerings": "خدمات",
    "notes": "یادداشت",
}


def _numbers(text: str) -> set[str]:
    return set(_NUMBERS.findall(normalize(text)))


def _text(document: dict) -> str:
    return document.get("text") or document.get("content") or ""


def asks_price(question: str) -> bool:
    return bool(set(tokens(question)) & _PRICE_WORDS)


def has_price(text: str) -> bool:
    return bool(set(tokens(text)) & _PRICE_WORDS) and bool(_numbers(text))


def citations(documents: list[dict]) -> list[dict]:
    items = []
    for document in documents:
        metadata = document.get("metadata") or {}
        source = metadata.get("source") or "دانش"
        text = _text(document)
        items.append({
            "id": document.get("id") or "",
            "source": source,
            "label": _LABELS.get(source, source),
            "excerpt": text[:280],
            "score": round(float(document.get("rerank_score") or document.get("score") or 0), 4),
        })
    return items


def guard(question: str, documents: list[dict], generated: str) -> dict:
    if not documents:
        return {"answer": ABSTAIN, "sources": [], "grounded": False, "abstained": True}

    if asks_price(question) and not any(has_price(_text(document)) for document in documents):
        return {"answer": ABSTAIN, "sources": [], "grounded": False, "abstained": True}

    context_numbers: set[str] = set()
    for document in documents:
        context_numbers |= _numbers(_text(document))

    draft = (generated or "").strip()
    if not draft:
        draft = f"بر اساس دانش ثبت‌شده: {_text(documents[0])}"
    elif _numbers(draft) - context_numbers:
        draft = f"بر اساس دانش ثبت‌شده: {_text(documents[0])}"

    if _numbers(draft) - context_numbers:
        return {"answer": ABSTAIN, "sources": [], "grounded": False, "abstained": True}

    return {
        "answer": draft,
        "sources": citations(documents),
        "grounded": True,
        "abstained": False,
    }
