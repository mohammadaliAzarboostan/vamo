def test_public_chat_cites_the_stored_hours(client):
    created = client.post(
        "/api/v1/auth/register",
        json={"email": "clinic@gmail.com", "password": "secretpass", "plan": "counter"},
    )
    token = created.json()["token"]
    published = client.post(
        "/api/v1/me/assistants",
        headers={"Authorization": f"Bearer {token}"},
        json={"name": "مطب روشن", "hours": "شنبه تا چهارشنبه ۹ تا ۱۸", "offerings": "ویزیت عمومی"},
    )
    slug = published.json()["slug"]

    response = client.post(f"/api/v1/public/{slug}/chat", json={"question": "ساعت کاری چیست؟"})
    assert response.status_code == 200
    body = response.json()
    assert "۹ تا ۱۸" in body["answer"]
    assert body["abstained"] is False
    assert any(source["source"] == "hours" for source in body["sources"])


def test_uploaded_note_is_searchable(index, tmp_path):
    from backend.rag.ingestion.indexer import indexer
    from backend.rag.services.chat_service import ChatService

    note = tmp_path / "menu.txt"
    note.write_text("قیمت قهوه ۴۵ هزار تومان", encoding="utf-8")
    assert indexer.process_file(str(note), "cafe000001") >= 1

    result = ChatService().send_message("قیمت قهوه چند است؟", "cafe000001")
    assert result["abstained"] is False
    assert "۴۵" in result["answer"]
