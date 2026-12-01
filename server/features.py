"""Switches for modes that are built but not open to players.

The nightly live game and the open table were on the live site from Nov 10 and 11, 2026. Ryan
hid both (decided Nov 20, 2026; live Dec 1) until later in development: no rows on the menu, no pages, no rooms,
and their room codes can't be joined. Everything they are made of is still here and still
tested, and one setting each brings them back, locally or as a Fly secret:

    LIVE_MODE=1     the nightly 9 PM Eastern game (server/live.py)
    OPEN_TABLE=1    the table that never closes (server/endless.py, Room.make_endless)

Read on each use, so a test can switch one on with monkeypatch.setenv.
"""

import os


def live_game() -> bool:
    return os.environ.get("LIVE_MODE", "0") == "1"


def open_table() -> bool:
    return os.environ.get("OPEN_TABLE", "0") == "1"
