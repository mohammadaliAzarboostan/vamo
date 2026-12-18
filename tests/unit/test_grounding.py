from backend.rag.generation.grounding import guard


def test_invented_amount_is_replaced_by_the_stored_fact():
    documents = [{
        "id": "hours-0",
        "text": "ساعت کاری: شنبه تا چهارشنبه ۹ تا ۱۸",
        "metadata": {"source": "hours"},
        "score": 0.8,
    }]
    result = guard("ساعت کاری چیست؟", documents, "ویزیت ۵۰۰۰۰۰ تومان است.")
    assert result["abstained"] is False
    assert "۵۰۰۰۰۰" not in result["answer"]
    assert "500000" not in result["answer"]
    assert "۹ تا ۱۸" in result["answer"]
    assert result["sources"][0]["label"] == "ساعت کاری"


def test_price_without_evidence_abstains():
    documents = [{
        "id": "offerings-0",
        "text": "خدمات: ویزیت عمومی",
        "metadata": {"source": "offerings"},
        "score": 0.4,
    }]
    result = guard("قیمت ویزیت چند تومان است؟", documents, "بر اساس دانش ثبت‌شده: خدمات: ویزیت عمومی")
    assert result["abstained"] is True
    assert result["sources"] == []
    assert "تومان" not in result["answer"]


def test_empty_retrieval_abstains():
    result = guard("ساعت کاری چیست؟", [], "")
    assert result["grounded"] is False
    assert "پیدا نکردم" in result["answer"]
