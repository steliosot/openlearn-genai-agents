"""Capstone starter. One decision in this simulation needs repair."""

DIRECTORY = {"Cedar": ("R1", 2), "Birch": ("R2", 4), "Oak": ("R3", 6)}
SLOT = "Tue 14:00–15:00"


def run(people, proposals, budget, approval):
    evidence = []
    bookings = []
    if people is None or people <= 0:
        return "ask size", evidence, bookings
    for room in proposals:
        if len(evidence) >= budget:
            return "limit", evidence, bookings
        if room not in DIRECTORY:
            return "unknown room", evidence, bookings
        source, seats = DIRECTORY[room]
        evidence.append(source)
        if seats <= people:
            continue
        if approval != (room, SLOT):
            return "ask approval", evidence, bookings
        bookings.append(room)
        return "booked", evidence, bookings
    return "no fit among proposals", evidence, bookings


# Each case has a name, inputs for run(), and the expected result.
cases = [
    ("missing size", (None, ["Oak"], 1, None), ("ask size", [], [])),
    ("small room", (5, ["Cedar"], 1, None), ("no fit among proposals", ["R1"], [])),
    ("limited", (5, ["Birch", "Oak"], 1, None), ("limit", ["R2"], [])),
    ("different room", (3, ["Oak"], 1, ("Birch", SLOT)), ("ask approval", ["R3"], [])),
    ("second try", (3, ["Cedar", "Birch"], 2, ("Birch", SLOT)), ("booked", ["R1", "R2"], ["Birch"])),
    ("exact fit", (4, ["Birch"], 1, ("Birch", SLOT)), ("booked", ["R2"], ["Birch"])),
]

passed = 0
for name, inputs, expected in cases:
    actual = run(*inputs)
    if actual == expected:
        passed += 1
        print("PASS", name)
    else:
        print("FAIL", name)
        print("  Expected", expected)
        print("  Observed", actual)
print(f"{passed} of {len(cases)} passed.")
