import pytest


@pytest.mark.skip(reason="دانشجو: با توکن دستیار بساز و GET /api/v1/public/{slug} را ۲۰۰ کن")
def test_published_assistant_is_readable_without_a_token(client):
    created = client.post(
        "/api/v1/auth/register",
        json={"email": "shop@gmail.com", "password": "secretpass", "plan": "counter"},
    )
    token = created.json()["token"]
    published = client.post(
        "/api/v1/me/assistants",
        headers={"Authorization": f"Bearer {token}"},
        json={"name": "مغازه نور", "hours": "۹ تا ۱۸", "offerings": "پارچه"},
    )
    assert published.status_code == 200
    slug = published.json()["slug"]
    public = client.get(f"/api/v1/public/{slug}")
    assert public.status_code == 200
    assert public.json()["name"] == "مغازه نور"
