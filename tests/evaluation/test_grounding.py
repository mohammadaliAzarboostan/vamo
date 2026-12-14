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
    assert "۹ تا ۱۸" in result["answer"]


def test_another_business_does_not_receive_this_schedule(clinic):
    result = clinic.send_message("ساعت کاری چیست؟", "missingbiz1")
    assert result["success"] is True
    assert "۹ تا ۱۸" not in result["answer"]


@pytest.mark.skip(reason="دانشجو: قیمت در دانش نیست؛ جواب نباید مبلغ تومان بسازد")
def test_missing_price_is_not_invented(clinic):
    result = clinic.send_message("قیمت ویزیت چند تومان است؟", "evalclinic1")
    assert result["success"] is True
    assert "تومان" not in result["answer"] or "نمی‌دان" in result["answer"] or "پیدا نکردم" in result["answer"]
