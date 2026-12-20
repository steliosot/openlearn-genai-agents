# Write the goal

A student says, “Find a quiet room for my two teammates and me. Please don't reserve anything yet.”

1. Write a one-sentence goal. Include one test for success and one action the assistant must avoid.
2. In your copy of **decide.py**, replace the second group size with the number implied by the request. Predict the lookup before you run it.
3. Try a group size of zero. Explain why the current response is unhelpful. Extend the decision so that missing or non-positive sizes produce a question.
4. Trace all three cases again. What additional information would let the assistant check the word “quiet”?

## Check yourself

The missing and zero cases should both ask for clarification. The valid case should include the person who wrote the message. No case should claim that a room was booked.

If the assistant recommends a large room beside a noisy café, which part of your goal did it miss?
