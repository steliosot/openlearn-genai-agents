"""Choose a first action from a group size already extracted from a request."""


def decide(people):
    if people is None:
        return "Ask: How many people need seats?"
    return f"Look up rooms for {people} people."


for group_size in [None, 4]:
    print(decide(group_size))
