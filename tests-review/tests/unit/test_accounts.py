import pytest

from backend.accounts import PLANS, normalize_phone


def test_country_code_mobile_becomes_local():
    assert normalize_phone("+989121112233") == "09121112233"


def test_short_number_is_rejected():
    with pytest.raises(ValueError):
        normalize_phone("0912")


def test_counter_plan_is_the_smallest():
    assert PLANS["counter"]["assistants"] == 1
    assert PLANS["counter"]["monthly_chats"] < PLANS["window"]["monthly_chats"]


def test_register_rejects_non_gmail(store):
    with pytest.raises(ValueError, match="جیمیل"):
        store.register("owner@yahoo.com", "secretpass", "counter")


def test_register_and_login_keep_the_chosen_plan(store):
    created = store.register("owner@gmail.com", "secretpass", "counter")
    assert created["plan"] == "counter"
    logged = store.login("owner@gmail.com", "secretpass")
    assert logged["plan"] == "counter"
    assert logged["token"]


@pytest.mark.skip(reason="دانشجو: رمز کوتاه‌تر از ۸ نویسه باید ValueError بدهد")
def test_short_password_is_rejected(store):
    with pytest.raises(ValueError):
        store.register("owner@gmail.com", "short", "counter")
