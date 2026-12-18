import pytest
from fastapi.testclient import TestClient

from backend.accounts import accounts
from backend.main import app


@pytest.fixture
def store(tmp_path, monkeypatch):
    """AccountStore روی فایل موقت، جدا از backend/data."""
    monkeypatch.setattr(accounts, "path", tmp_path / "accounts.json")
    monkeypatch.setattr(accounts, "data", {"users": [], "otps": []})
    return accounts


@pytest.fixture
def client(store):
    return TestClient(app)


@pytest.fixture(autouse=True)
def index(tmp_path, monkeypatch):
    from backend.rag.retrieval import vector_store as store_module

    monkeypatch.setattr(store_module.vector_store, "file", tmp_path / "index.json")
    monkeypatch.setattr(store_module.vector_store, "rows", [])
    return store_module.vector_store
