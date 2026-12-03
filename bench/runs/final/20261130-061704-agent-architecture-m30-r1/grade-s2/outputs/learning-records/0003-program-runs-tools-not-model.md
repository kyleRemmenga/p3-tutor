# The model only requests tools; Riley still credits the model with running them

Riley is solid on the loop's shape (q1), that a model's output is a tool request (q2 in s2) and that results are fed back as input (q5). Still wrong in both attempts: the belief that the model runs the tools itself (q4 reasoning). Not stable across attempts: why a step limit is needed (q3) and that tool descriptions, not just names, tell the model which tool to use (q6).

**Evidence:** quiz 0001, submissions s1 and s2, items q2, q3, q4, q6.

**Implications:** Before context and memory, spend a short stretch on who does what: the model writes requests, the program executes them, enforces limits and returns results. Have Riley write a check_calendar description.
