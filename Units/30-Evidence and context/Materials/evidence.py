"""Retrieve a small context using a room and topic supplied by the learner."""

import re

RECORDS = {
    "R1": "Birch seats four people.",
    "R2": "Birch has a whiteboard.",
    "R3": "Birch is in the east wing.",
    "R4": "Cedar has a projector.",
}


def retrieve(room, topic):
    needed = {room.casefold(), topic.casefold()}
    matches = []
    for source, record in RECORDS.items():
        words = set(re.findall(r"\w+", record.casefold()))
        if needed <= words:
            matches.append(f"[{source}] {record}")
    return matches


for topic in ["whiteboard", "projector"]:
    print("Birch /", topic)
    matches = retrieve("Birch", topic)
    for result in matches or ["No matching record."]:
        print(result)
