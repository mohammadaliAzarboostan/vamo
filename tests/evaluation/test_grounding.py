"""پاسخ باید از دانش همان کسب‌وکار بیاید."""

import pytest

from backend.rag.services.chat_service import ChatService
from backend.rag.services.knowledge_service import KnowledgeService


@pytest.fixture
def clinic(index):
    KnowledgeService().add_profile(
        "evalclinic1",
        {
            "name": "مطب روشن",
            "trade": "clinic",
            "city": "تهران",
            "tone": "calm",
            "offerings": "ویزیت عمومی",
            "hours": "شنبه تا چهارشنبه ۹ تا ۱۸",
        },
    )
    return ChatService()


def test_hours_answer_quotes_the_stored_schedule(clinic):
    result = clinic.send_message("ساعت کاری چیست؟", "evalclinic1")
    assert result["success"] is True
    assert result["grounded"] is True
    assert result["abstained"] is False
    assert "۹ تا ۱۸" in result["answer"]
    assert any(source["source"] == "hours" for source in result["sources"])


def test_another_business_does_not_receive_this_schedule(clinic):
    result = clinic.send_message("ساعت کاری چیست؟", "missingbiz1")
    assert result["success"] is True
    assert result["abstained"] is True
    assert "۹ تا ۱۸" not in result["answer"]


def test_missing_price_is_not_invented(clinic):
    result = clinic.send_message("قیمت ویزیت چند تومان است؟", "evalclinic1")
    assert result["success"] is True
    assert result["abstained"] is True
    assert "تومان" not in result["answer"]
    assert "پیدا نکردم" in result["answer"]


def test_stored_price_is_quoted(index):
    KnowledgeService().add_profile(
        "evalclinic2",
        {
            "name": "مطب روشن",
            "trade": "clinic",
            "city": "تهران",
            "offerings": "ویزیت عمومی ۲۵۰ هزار تومان",
            "hours": "۹ تا ۱۸",
        },
    )
    result = ChatService().send_message("قیمت ویزیت چند است؟", "evalclinic2")
    assert result["success"] is True
    assert result["abstained"] is False
    assert "۲۵۰" in result["answer"]
    assert any(source["source"] == "offerings" for source in result["sources"])
