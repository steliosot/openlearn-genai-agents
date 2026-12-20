# Tests that tell a story

A model can phrase the same useful answer in several ways. Checking every word of a reply can make a good answer fail. Instead, choose **observable behaviour** that matters to the student.

For example, “Can three of us use Birch?” has several possible phrasings for a good answer. A test can check that the proposed room has at least three seats, that the claim cites its source and that a question alone creates no booking.

## How to read the test lab

**evaluate.py** combines the ideas from the last five units. Each case supplies a group size, a list of room names proposed by a simulated model, a lookup budget and a student's confirmed choice. Every case starts with a fresh directory for one slot, Tuesday at 14:00.

The host returns three observable facts.

- **Status** records how the run ended.
- **Evidence** lists the directory IDs consulted, in order.
- **Bookings** contains the names of any rooms reserved in the simulation.

For a group of three, the script can first try Cedar, which has two seats, then Birch, which has four. If the student approved Birch, the expected result is `("booked", ["R1", "R2"], ["Birch"])`.

## Debug one decision at a time

Find the first difference between the expected and actual traces. Was the wrong room checked? Did the program stop too early? Did it overlook a condition for ending the search?

A **regression test** preserves a case that once failed so the same mistake is easier to notice in future. After repairing a bug, run the other cases too. A change that accepts every room could fix one test and break several others.

Our simulated model always proposes the same names for the same case. The tests tell us how the host handles those proposals. What would you measure if a live model sometimes proposed a different room?
