# A change of plan

Replace the final five print statements in **approve.py** with this sequence. A friend has changed the meeting time.

```python
later = ("Birch", "Tue 15:00–16:00")
available.add(later)
print(reserve(later, birch))
print(reserve(later, later))
print(reserve(later, later))
print("Bookings:", len(booked))
```

1. Predict the booking count after each call. Run the file and explain each status.
2. Now remove the line that adds the later slot. Run the whole script again. Which check stops a confirmed request?
3. Write the new confirmation message you would show the student if the only available option were Oak at the original time.

## Check yourself

The first run should create one booking. The second should create none. Your message should name the proposed room, day and time and give the student a way to decline.
