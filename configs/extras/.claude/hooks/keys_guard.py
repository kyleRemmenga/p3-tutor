#!/usr/bin/env python3
"""PreToolUse guard: keeps the quiz answer keys in keys/ away from the main conversation.

Claude Code sends the tool call as JSON on stdin. Inside a subagent the input carries
`agent_type` (the subagent's name); in the main conversation it does not. So:

  - agent_type in ALLOWED  -> exit 0, the call goes ahead.
  - anything else          -> if the call names keys/, exit 2 with a message on stderr
                              (the model sees it); otherwise exit 0.

ALLOWED is only `grader`. A key is one more place an answer could leak from, so only the
agent that needs the key to give a verdict may read it. The quiz and grade reviewers are
not allowed: they check items and verdicts, and the grader can pass them what they need.

Why a hook: a permission deny rule would block the grader too, and a hook cannot lift a deny;
a hook in a subagent's frontmatter does not run in `claude -p` sessions, which the bench uses.

Known gaps: a command that builds the name (`cat k*/0001.json`, `cat $(echo ke)ys/...`)
and a Grep from the workspace root with no path that sweeps into keys/. This script exits 2
on input it cannot read, so a crash cannot silently let a call through.
"""
import json
import re
import sys

ALLOWED = {"grader"}

# "keys" as its own path part or word: keys/x, ./keys, keys\x, tutor/keys, `cd keys`.
# Not api-keys.md, monkeys, keys_old.
KEYS = re.compile(r"(?<![A-Za-z0-9_.-])keys(?![A-Za-z0-9_-])", re.IGNORECASE)


def strings(value, skip=()):
    """Every string in a tool_input, except the values of the keys in `skip`."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for k, v in value.items():
            if k not in skip:
                yield from strings(v, skip)
    elif isinstance(value, list):
        for v in value:
            yield from strings(v, skip)


def forms(text):
    """The text as a shell or Windows path would read it: quotes and backticks dropped
    ("ke""ys"/x), and a backslash either a separator (keys\\x) or an escape (k\\eys)."""
    bare = re.sub(r"""["'`]""", "", text)
    return (bare.replace("\\", "/"), bare.replace("\\", ""))


def names_keys(tool_name, tool_input):
    # A Grep pattern is what to search for, not where; the path and glob say where.
    skip = ("pattern",) if tool_name == "Grep" else ()
    return any(KEYS.search(f) for s in strings(tool_input, skip) for f in forms(s))


def main():
    try:
        data = json.load(sys.stdin)
        if not isinstance(data, dict):
            raise ValueError("input is not an object")
    except Exception as err:
        print(f"keys guard: could not read the hook input ({err}); blocking to be safe.", file=sys.stderr)
        return 2

    if data.get("agent_type") in ALLOWED:
        return 0

    if names_keys(data.get("tool_name", ""), data.get("tool_input") or {}):
        print(
            "Blocked: keys/ holds the quiz answer keys, and only the grader subagent may read them. "
            "Do not read, search or list keys/ from here. To grade a submission, start the grader "
            "subagent (the /grade skill does this) and use its report.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
