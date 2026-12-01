"""The live game and the open table are built but hidden (Ryan, Nov 20, 2026): not on the menu,
not reachable, not joinable, until one setting each switches them back on."""

import asyncio

from fastapi.testclient import TestClient

from server import app as app_module
from server import endless, features, live
from server.rooms import ENDLESS_CODE, Hub
from server.tests.test_rooms import QUESTIONS, Clock, receive_until
from server.tests.test_social import app_db  # noqa: F401  (fixture)


def test_both_are_off_unless_switched_on(monkeypatch):
    monkeypatch.delenv("LIVE_MODE", raising=False)
    monkeypatch.delenv("OPEN_TABLE", raising=False)
    assert (features.live_game(), features.open_table(), live.enabled()) == (False, False, False)
    for off in ("0", "", "yes"):
        monkeypatch.setenv("LIVE_MODE", off)
        monkeypatch.setenv("OPEN_TABLE", off)
        assert (features.live_game(), features.open_table()) == (False, False)
    monkeypatch.setenv("LIVE_MODE", "1")
    assert (features.live_game(), features.open_table(), live.enabled()) == (True, False, True)
    monkeypatch.setenv("OPEN_TABLE", "1")
    assert features.open_table() is True


def test_their_pages_say_closed(app_db, monkeypatch):
    monkeypatch.delenv("LIVE_MODE", raising=False)
    monkeypatch.delenv("OPEN_TABLE", raising=False)
    client = TestClient(app_module.app)
    closed_table, closed_game = client.get("/api/open"), client.get("/api/live")
    assert (closed_table.status_code, closed_table.json()["detail"]) == (404, endless.CLOSED)
    assert (closed_game.status_code, closed_game.json()["detail"]) == (404, live.CLOSED)
    assert client.get("/api/config").json()["open_table"] is False
    # Asking about the table never opens it.
    assert ENDLESS_CODE not in app_module.hub.rooms
    # Switched on, the same addresses answer and the menu is told.
    monkeypatch.setenv("LIVE_MODE", "1")
    monkeypatch.setenv("OPEN_TABLE", "1")
    assert client.get("/api/open").json()["code"] == "OPEN"
    assert client.get("/api/live").json()["hour"] == 21
    config = client.get("/api/config").json()
    assert (config["live_game"], config["open_table"]) == (True, True)


def test_the_open_tables_code_cannot_be_joined(app_db, monkeypatch):
    monkeypatch.delenv("OPEN_TABLE", raising=False)
    app_module.hub.rooms.pop(ENDLESS_CODE, None)
    client = TestClient(app_module.app)
    for code in ("OPEN", "open", "LIVE"):
        with client.websocket_connect("/ws") as phone:
            phone.send_json({"type": "join", "room_code": code, "name": "Gus"})
            assert receive_until(phone, lambda m: m["type"] == "error")["code"] == "room_not_found"
    assert ENDLESS_CODE not in app_module.hub.rooms
    # Switched on, the same code seats a player at a table opened for them.
    monkeypatch.setenv("OPEN_TABLE", "1")
    try:
        with client.websocket_connect("/ws") as phone:
            phone.send_json({"type": "join", "room_code": "OPEN", "name": "Gus"})
            assert receive_until(phone, lambda m: m["type"] == "joined")["room_code"] == "OPEN"
    finally:
        room = app_module.hub.rooms.pop(ENDLESS_CODE, None)
        if room is not None and room.timer_task:
            room.timer_task.cancel()


def test_the_table_itself_still_works_when_asked_for_directly():
    # The switch closes the doors; the room behind them is unchanged and stays under test.
    async def scenario():
        hub = Hub(QUESTIONS, clock=Clock())
        return hub.endless_table()

    room = asyncio.run(scenario())
    assert room.endless and room.code == ENDLESS_CODE
