# Capstone project

Prepare a short demonstration for the campus team. They need evidence that the assistant can recommend a suitable room and respect the student's choice.

## Reproduce the problem

Run **evaluate.py** unchanged and copy the failed case. Trace the values of `people`, `seats`, `approval` and `evidence` at the decision that went wrong. Explain the issue in one sentence a student would understand.

## Repair and extend

1. Change one decision in `run`. Keep the expected results intact. Run all six tests again.
2. Add a seventh test to the `cases` list. Use a group of two, one proposed room called Cedar, one lookup and no approval. Decide what evidence should be returned and whether the assistant should reserve anything.
3. Try your new test with the original decision rule. Does it expose the bug too? Restore your repair and run the complete suite.

## Share your findings

Keep your revised program and a short report with the before and after counts, the reason for the change and one question the tests leave unanswered. Propose a way to test a live model using two different phrasings of the same request. Which output could vary and which behaviour must stay the same?

## Check yourself

The starter should pass five of six cases. Your repaired program should pass all seven, including the one you wrote. A missing approval must always leave the booking list empty.
