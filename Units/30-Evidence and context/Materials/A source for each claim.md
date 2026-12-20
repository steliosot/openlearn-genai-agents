# A source for each claim

Our campus directory is fictional. To check a claim about a room, the model needs access to a relevant record. **Retrieval** selects relevant records. The host can include them in the **context**, the information the model receives for its next decision. Generating an answer from retrieved records is often called retrieval-augmented generation, or RAG.

Here is a small context we could send to a model.

```text
Task: Answer from the records. Cite each fact by ID.
If a fact is missing, say which information you need.

Question: Does Birch have a whiteboard?
[R2] Birch has a whiteboard.
[R3] Birch is in the east wing.
```

A concise response would be “Yes, Birch has a whiteboard [R2].” The location is accurate but irrelevant. Adding “and it's free at noon” would go beyond the evidence.

## How our retriever works

For each question, supply a room name and a topic. **evidence.py** checks whether both appear as whole words in each record. The question about a whiteboard in Birch produces the pair `Birch` and `whiteboard`. A record about a whiteboard in Cedar fails the room test.

Our script prints the selected evidence. You will play the role of the generator when you draft a reply. This lets you inspect two different mistakes independently.

- A retrieval mistake leaves a relevant record out of the context.
- A generation mistake makes a claim that the selected records cannot support.

A word match alone cannot establish the meaning of a record. Both “Birch has a projector” and “Birch has no projector” match the same two words.

<!-- openlearn:question
prompt: "Two undated records disagree about a projector in Birch. Which response is best supported?"
choices:
  - "The records disagree. I’ll need a current equipment list."
  - "Birch has a projector because one record says so."
  - "Birch has no projector because the second record says so."
correct: 1
hint: "What would let you decide which record describes the room today?"
-->

<!-- openlearn:question
for: "Materials/evidence.py"
prompt: "In evidence.py, why does the search for a projector in Birch skip record R4?"
choices:
  - "The word projector is missing from R4."
  - "R4 names Cedar, so only one search term matches."
  - "The search stops after the first Birch record."
correct: 2
hint: "Which two whole words must occur together in the same record?"
-->
