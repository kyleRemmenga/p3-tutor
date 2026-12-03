---
name: code-example
description: Write one short runnable Python example for a topic the learner names, with comments in the code, and explain it step by step in the chat; use it when the learner asks for a code example, a snippet or a demo of a concept, not for a lesson, a quiz, a grade or a question.
argument-hint: "Which topic should the example show?"
---

# Code example

You give the learner one short Python example of one topic, in code they could paste into a file and run, and walk them through it.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
If it really asks for a lesson, a quiz, a grade or an answer to a question, that is another skill's job (`/teach`, `/quiz`, `/grade`, `/tutor`): say so in one sentence and use it.
A request that names a topic gets done now, without stopping to ask first; put any question for the learner at the end of your final message, since there may be no one to answer it before the session ends.

## Read first

Read `PREFERENCES.md` and `NOTES.md`, and `MISSION.md` when it exists.
`PREFERENCES.md` says how to talk to this learner, and what they already know in `NOTES.md` sets the level of the example: use nothing they have not met without saying what it is.
Use Read, Glob and Grep to look around and Write to create the file; this job needs no shell.
Do not open `keys/`.

## Write the example

1. **Pick one idea** the topic turns on, and show only that.
   Two ideas make two examples; do one and offer the other at the end.
2. **Keep it short:** about 10 to 30 lines of Python 3 using only the standard library, so it runs as it stands with `python example.py`.
   No input from the user, no files, no network, and no random values without a fixed seed, so every run prints the same thing.
3. **Make it print something that shows the idea,** so running it teaches as much as reading it.
4. **Comment it:** a comment above each step saying what it does and why, in plain words; not a comment that repeats the line.
5. **Trace it before you hand it over.**
   You cannot run it, so read it line by line and work out the output by hand; the output you state must be what Python prints, character for character, and the code must have no syntax or name error.
   Fix the code until the trace holds.
6. **Write it** to `examples/<topic-slug>.py` with the Write tool, with a docstring of one line naming the topic.

## Explain it step by step

In the chat, after the path:

- Show the code once, in a fenced block, the same as the file.
- Then walk through it in numbered steps, one per block of code: what it does, why it is there, and what the learner should notice.
  Use the learner's own examples from `PREFERENCES.md` when one fits.
- Give the output it prints, then one sentence on what that output shows.
- End with one small change to try ("change X to Y and predict what prints"), without giving the result.

Keep it as long as `PREFERENCES.md` asks, no longer: no filler and no praise beyond what it allows.
