# Before making a change

Reading a directory retrieves information. Reserving a room changes what other students can book. This kind of change is called a **side effect**. A model can prepare a proposal, while a person decides whether that proposal should take effect.

## A concrete decision

Imagine the app shows a confirmation card for a single one-hour slot.

> Reserve Birch on Tuesday from 14:00 to 15:00?
>
> **Confirm** · **Cancel**

Clicking Confirm applies to that room and that time. If Birch becomes unavailable and the agent suggests Oak, the person deserves a fresh choice.

In **approve.py**, each proposed booking is a tuple containing a room and a slot. The simulated confirmation is supplied separately. The host checks three things before writing a booking.

1. Does the proposed booking equal the one the person confirmed?
2. Has the same booking already been recorded?
3. Is the slot still available?

This order gives a repeated request a precise explanation. Think about a student pressing Confirm twice because the first click appeared slow.

## What the simulation leaves out

A real app would get confirmation through an independent user interface and tie it to the correct user and request. It would also need the booking service to handle simultaneous requests. Two people might click Confirm before either sees a change in availability.

Here, one Python process handles a single student's attempts in order. The model never supplies its own approval.

<!-- openlearn:question
prompt: "A student confirms Birch for Tuesday afternoon, but only Oak remains available at that time. What should the assistant do?"
choices:
  - "Reserve Oak because the time is unchanged."
  - "Ask the student to confirm Oak for that time."
  - "Move Birch to another time without asking."
correct: 2
hint: "Which details did the student see when they confirmed the original booking?"
-->

<!-- openlearn:question
for: "Materials/approve.py"
prompt: "In approve.py, why does the final repeated booking request return Already recorded?"
choices:
  - "The program checks existing bookings before checking availability."
  - "The second click restores the slot to the available set."
  - "A matching confirmation always means the booking already exists."
correct: 1
hint: "On the second attempt, which check does the program reach first after matching the confirmation?"
-->
