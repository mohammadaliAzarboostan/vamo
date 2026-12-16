from backend.rag.text_norm import expand_query_tokens, normalize, tokens


def test_persian_digits_become_ascii():
    assert normalize("ساعت ۰۹") == "ساعت 09"


def test_arabic_yeh_and_kaf_become_persian():
    assert normalize("يک") == "یک"


def test_price_query_gains_the_cost_synonym():
    expanded = expand_query_tokens("قیمت ویزیت")
    assert "قیمت" in expanded
    assert "هزینه" in expanded


def test_stopwords_are_dropped_from_tokens():
    assert "است" not in tokens("ساعت کاری چیست است")
    assert "ساعت" in tokens("ساعت کاری چیست است")
