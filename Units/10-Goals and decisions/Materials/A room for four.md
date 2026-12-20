# A room for four

A student writes, “We need a study room.” A language model could draft a friendly reply or propose a room name. Neither tells us how many people must fit. Even a plausible name needs checking against the campus directory.

A **generative model** produces content from the context it receives. That content can include a question, a proposed action or a final answer. In this course, an **agent** is a system that pursues a goal by choosing actions, observing results and deciding what to do next. A host program gives the model context, carries out allowed actions and enforces limits.

## Start with a small goal

> Recommend a room with enough seats. Ask for the group size when it is missing. Cite the room record. Leave the final booking to the student.

There are four things we can check after a run. Did the assistant learn the size? Did the chosen room have enough seats? Which record supports the answer? Did anything get booked?

| What we know | Next action | Reason |
| --- | --- | --- |
| No group size | Ask the student | We cannot test capacity yet. |
| Four students | Look up room capacities | We can compare a number with a requirement. |
| Four students, Cedar seats two | Try another room | The observation rules Cedar out. |
| Four students, Birch seats four | Recommend Birch and stop | Capacity meets the goal exactly. |

## Where the model fits

Imagine giving the model this instruction.

> Decide one next step. Ask a single question if the group size is missing. Otherwise request a capacity lookup. Do not invent a room or make a reservation.

In **decide.py**, a Python function plays the part of that model. It receives an already interpreted group size. The script prints the proposed next step and stops. A live model would also need to interpret phrases like “my partner and I”. It could make a mistake even when the instruction is clear.

You can trace each decision on paper or run a personal copy of `decide.py`. On a Mac, type `python3` and a space in Terminal, drag in the saved file and press Return.

<!-- openlearn:question
prompt: "Four students need a room with a whiteboard. You know only that Birch seats four. What should the assistant do next?"
choices:
  - "Recommend Birch because the seats are enough."
  - "Ask the students for their group size again."
  - "Check whether Birch has a whiteboard."
correct: 3
hint: "Which part of the request still lacks supporting evidence?"
-->

<!-- openlearn:question
for: "Materials/decide.py"
prompt: "What does decide.py do when the group size is zero?"
choices:
  - "It proposes a lookup for zero people."
  - "It asks how many people need seats."
  - "It ends without proposing an action."
correct: 1
hint: "Does the condition inside decide treat zero and a missing value the same way?"
-->
