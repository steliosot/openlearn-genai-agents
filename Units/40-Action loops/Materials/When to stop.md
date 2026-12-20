# When to stop

A room assistant may need several actions to reach a decision. A **loop** gives the model a chance to change its next action after each observation. The host keeps **state**, a record of what has happened so far.

Imagine the next request sent to a model.

```text
Goal: Find a room for four people.
Rooms: Cedar, Birch, Oak.
Observations: Cedar seats two.
Remaining lookups: 2.
Choose one untried room or finish with a supported result.
```

Suppose the model proposes Birch. The host checks the proposal and looks up the capacity. Birch has four seats. The goal is met, so the host can end the search. Looking up Oak would cost another call without improving the answer to “find any room that fits”.

## Follow the state by hand

| Before the lookup | Action | Observation | Next decision |
| --- | --- | --- | --- |
| No rooms checked | Look up Cedar | Two seats | Continue |
| Cedar checked | Look up Birch | Four seats | Stop for a group of four |

In **loop.py**, the selector always proposes the first untried room. A model could use preferences to choose a different order. Either way, the host enforces the limit and checks the capacity.

## Know what the stopping reason means

A search that tried every room can report that no listed room fits. A search that ran out of calls can only report what it checked. This difference matters when someone is about to walk across campus.

If the goal were “find the smallest room that fits”, when would the first match be enough?
