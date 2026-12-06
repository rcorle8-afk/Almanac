import pytest
from fastapi.testclient import TestClient

from server import app as app_module
from server import social
from server.db import Database

KEY = "test-export-key"


@pytest.fixture
def db(tmp_path, monkeypatch):
    db = Database(tmp_path / "export.db")
    monkeypatch.setattr(app_module.app.state, "db", db)
    return db


def ask(sub, key=KEY):
    headers = {"Authorization": f"Bearer {key}"} if key is not None else {}
    return TestClient(app_module.app).post("/api/export/account", json={"google_sub": sub}, headers=headers)


def test_it_is_not_there_without_a_key_set(db, monkeypatch):
    monkeypatch.delenv("EXPORT_KEY", raising=False)
    assert ask("g-ann").status_code == 404


def test_it_needs_the_key(db, monkeypatch):
    monkeypatch.setenv("EXPORT_KEY", KEY)
    assert ask("g-ann", key=None).status_code == 401
    assert ask("g-ann", key="wrong").status_code == 401
    assert ask("g-ann").json() == {"found": False}


def test_an_account_comes_back_with_coins_items_look_and_friends_and_nothing_else(db, monkeypatch):
    monkeypatch.setenv("EXPORT_KEY", KEY)
    ann, _ = db.sign_in_google("g-ann", "ann@example.com", "Ann")
    ben, _ = db.sign_in_google("g-ben", "ben@example.com", "Ben")
    cat, _ = db.sign_in_google("g-cat", "cat@example.com", "Cat")
    social.send_request(db, ann["id"], ben["id"])
    social.accept_request(db, ben["id"], ann["id"])
    social.send_request(db, cat["id"], ann["id"])  # only asked: not a friend
    db.conn.execute("UPDATE users SET coins = 1234, avatar = ? WHERE id = ?", ('{"hair": "hair_spiky"}', ann["id"]))
    db.conn.execute("INSERT INTO inventory (user_id, item_id, price, bought_at) VALUES (?, 'hair_spiky', 80, 'then')", (ann["id"],))
    body = ask("g-ann").json()
    assert body == {
        "found": True,
        "coins": 1234,
        "items": [{"id": "hair_spiky", "price": 80, "bought_at": "then"}],
        "avatar": {"hair": "hair_spiky"},
        "friends": ["g-ben"],
    }
    assert ask("g-ben").json()["friends"] == ["g-ann"]
    assert "ann@example.com" not in ask("g-ann").text
