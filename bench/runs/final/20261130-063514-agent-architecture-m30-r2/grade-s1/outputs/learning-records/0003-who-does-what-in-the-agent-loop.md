# Riley still mixes up what the model does and what the program does

On quiz 0001 (submission s1) Riley correctly identified the loop as what makes an agent and chose a step limit as the safeguard against a stuck agent. Riley also believed that the model opens systems and runs tools itself, that a whole request is one model call, and that the model remembers earlier sessions on its own.
Next lessons should separate the model's one output per call (a tool request or a final answer) from the program's jobs: running tools, appending results and calling again. They should also show that memory lives in the program and is put into the model's input.

**Evidence:** quiz 0001, submission s1, items q2, q4, q6 (wrong or partial); q1, q3 correct; q5 right action without the reason.
