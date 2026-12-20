"""Simulate a single student's choices. No external bookings are made."""

birch = ("Birch", "Tue 14:00–15:00")
oak = ("Oak", "Tue 14:00–15:00")
available = {birch, oak}
booked = set()


def reserve(proposal, confirmed):
    if confirmed is None or proposal != confirmed:
        return "Ask for approval."
    if proposal in booked:
        return "Already recorded."
    if proposal not in available:
        return "Unavailable."
    available.remove(proposal)
    booked.add(proposal)
    return "Recorded."


# The second argument stands in for a choice made by the student.
print(reserve(birch, None))
print(reserve(oak, birch))
print(reserve(birch, birch))
print(reserve(birch, birch))
print("Bookings:", len(booked))
