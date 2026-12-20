"""Check a proposed call before consulting the fictional campus directory."""

import json

SEATS = {"Cedar": 2, "Birch": 4}


def execute(text):
    try:
        call = json.loads(text)
    except json.JSONDecodeError:
        return {"status": "invalid JSON"}

    if not isinstance(call, dict) or set(call) != {"tool", "room"}:
        return {"status": "wrong fields"}
    if call["tool"] != "lookup":
        return {"status": "unknown tool"}

    room = call["room"]
    if not isinstance(room, str) or not room.strip():
        return {"status": "invalid room"}
    room = room.strip()
    if room not in SEATS:
        return {"status": "no match", "room": room}
    return {"status": "found", "room": room, "seats": SEATS[room]}


for proposal in ['{"tool":"lookup","room":"Birch"}', '{"tool":"reserve","room":"Birch"}']:
    print(execute(proposal))
