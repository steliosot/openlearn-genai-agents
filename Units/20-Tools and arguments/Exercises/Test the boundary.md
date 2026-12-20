# Test the boundary

Copy **room_tool.py**. Replace the final loop with the following experiment.

```python
for proposal in [
    '{"tool":"lookup","room":"Maple"}',
    '{"tool":"lookup","room":["Cedar"]}',
    '{"tool":"lookup","room":"Cedar"',
    '{"tool":"lookup","room":"Cedar"}',
]:
    print(execute(proposal))
```

1. Predict which inputs will reach the directory. For each of the others, circle the first thing that needs repair.
2. Run the experiment and compare the status of each result with your prediction.
3. Add a fifth proposal containing an extra field called `seats` with the value 50. Why should a caller have no say in the number returned by the directory?

## Check yourself

Two of the first four proposals should reach the directory. Only one should return a seat count. The fifth should fail the field check. Decide whether each failure calls for reformatting, a different room or asking the student a question.
