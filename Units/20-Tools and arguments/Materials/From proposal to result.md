# From proposal to result

A **tool** is a function the host program makes available to an agent. The model can ask for a lookup by producing a structured proposal. The host decides whether to run it and returns an **observation**, the result of the action.

For a group of four, the model might propose this JSON object.

```json
{"tool": "lookup", "room": "Birch"}
```

The value of `tool` names the operation. The value of `room` is an argument passed to that operation. Our classroom protocol accepts exactly these two fields. A string such as `"Birch"` is a valid room argument. A list such as `["Birch"]` is outside the contract.

## Trace the host

1. **Parse** the JSON text into Python values. A missing closing brace can stop us here.
2. **Check** the shape, operation and argument. Reject unexpected operations or extra fields.
3. **Look up** the room in the directory. Return a result with its status and any known seat count.
4. **Compare** the observation with the goal. Four seats are enough for four people.

A missing room in the directory gives us a different problem from malformed JSON. A model can retry a broken request in the correct shape. Repeating an unchanged lookup for an unknown room gives us no new evidence.

## Read the result carefully

The directory records how many seats a room has. The booking calendar records which times are available. Each tool can support a different claim.

<!-- openlearn:question
prompt: "A lookup confirms that Birch seats four. What evidence would establish whether the group can use it at noon on Tuesday?"
choices:
  - "A second lookup of Birch’s capacity."
  - "A calendar check for Birch at the requested time."
  - "A list of other rooms that seat four."
correct: 2
hint: "What information about the request would be missing from the directory record?"
-->

<!-- openlearn:question
for: "Materials/room_tool.py"
prompt: "What status does room_tool.py return for a lookup of Birch with an extra field named seats?"
choices:
  - "found"
  - "invalid room"
  - "wrong fields"
correct: 3
hint: "Which check runs before the host examines the room name?"
-->
