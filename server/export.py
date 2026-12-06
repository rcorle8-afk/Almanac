"""One account's coins, items, look and friends, for a sister game to copy (Ryan, Dec 5, 2026).

Rumpus, the party game built on the same platform, carries an Almanac player over the first
time they sign in there with the same Google account: it asks this server for the account and
copies it once. After that the two games' wallets are separate; nothing here changes.

    POST /api/export/account   {"google_sub": "..."}   Authorization: Bearer <EXPORT_KEY>

Server to server only. The key is a secret both servers hold (EXPORT_KEY here, a Fly secret,
never in the repo); with it unset the endpoint answers 404 as if it weren't there. The Google
id travels in the body, never in the address, so it stays out of access logs. The answer
carries no email, name or account id: coins, the inventory, the avatar, and the Google ids of
the account's friends (which is all the other game can match its own accounts by). Groups,
XP, prestige and achievements are not exported. Read-only.
"""

from __future__ import annotations

import hmac
import json
import logging
import os

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, Field

log = logging.getLogger("almanac.export")
router = APIRouter()


class AccountRequest(BaseModel):
    google_sub: str = Field(min_length=1, max_length=255)


def _authorize(request: Request) -> None:
    key = os.environ.get("EXPORT_KEY", "")
    if not key:
        raise HTTPException(404, "Not found")
    scheme, _, given = request.headers.get("authorization", "").partition(" ")
    if scheme.lower() != "bearer" or not hmac.compare_digest(given.strip().encode(), key.encode()):
        raise HTTPException(401, "Not allowed")


def account(db, google_sub: str) -> dict:
    with db.lock:
        user = db.conn.execute("SELECT id, coins, avatar FROM users WHERE google_sub = ?", (google_sub,)).fetchone()
        if user is None:
            return {"found": False}
        items = db.conn.execute(
            "SELECT item_id, price, bought_at FROM inventory WHERE user_id = ? ORDER BY bought_at", (user["id"],)
        ).fetchall()
        friends = db.conn.execute(
            "SELECT u.google_sub FROM friendships f "
            "JOIN users u ON u.id = CASE WHEN f.user_a = ? THEN f.user_b ELSE f.user_a END "
            "WHERE f.user_a = ? OR f.user_b = ?",
            (user["id"],) * 3,
        ).fetchall()
    try:
        avatar = json.loads(user["avatar"]) if user["avatar"] else {}
    except ValueError:
        avatar = {}
    return {
        "found": True,
        "coins": user["coins"],
        "items": [{"id": row["item_id"], "price": row["price"], "bought_at": row["bought_at"]} for row in items],
        "avatar": avatar if isinstance(avatar, dict) else {},
        "friends": [row["google_sub"] for row in friends],
    }


@router.post("/api/export/account")
def export_account(body: AccountRequest, request: Request) -> dict:
    _authorize(request)
    result = account(request.app.state.db, body.google_sub)
    log.info("account export found=%s", result["found"])  # never the id
    return result
