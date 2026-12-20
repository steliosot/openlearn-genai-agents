"""Try rooms in order and count each lookup against a fixed budget."""

SEATS = {"Cedar": 2, "Birch": 4, "Oak": 6}


def propose(checked):
    return next((room for room in SEATS if room not in checked), None)


def search(people, budget):
    checked = {}
    while True:
        room = propose(checked)
        if room is None:
            return "All checked. No room fits."
        if len(checked) >= budget:
            return "Limit reached. Some rooms remain unchecked."
        checked[room] = SEATS[room]
        print(f"Lookup {len(checked)}: {room} seats {checked[room]}.")
        if checked[room] >= people:
            return f"Match: {room}."


print(search(people=5, budget=3))
