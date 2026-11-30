"""The tutor's guard (tutor/.claude/hooks/keys_guard.py) and its hook entry in tutor/.claude/settings.json.

Each test runs the script the way Claude Code does: as a subprocess with the PreToolUse hook input as
JSON on stdin. Exit 2 blocks the call and the model sees stderr; exit 0 lets it go ahead. No test calls Claude.
"""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUARD = ROOT / "tutor" / ".claude" / "hooks" / "keys_guard.py"
SETTINGS = ROOT / "tutor" / ".claude" / "settings.json"


def run_guard(payload=None, *, raw: str | None = None):
    text = raw if raw is not None else json.dumps(payload)
    proc = subprocess.run([sys.executable, str(GUARD)], input=text, capture_output=True, text=True)
    return proc.returncode, proc.stderr


def call(name: str, agent: str | None = None, **tool_input) -> dict:
    data = {"tool_name": name, "tool_input": tool_input}
    if agent is not None:
        data["agent_type"] = agent
    return data


class BlocksTheMainConversation(unittest.TestCase):
    def assertBlocked(self, payload):
        code, err = run_guard(payload)
        self.assertEqual(code, 2, f"should block: {payload}")
        self.assertIn("keys/", err)
        self.assertIn("grader", err)

    def test_read(self):
        self.assertBlocked(call("Read", file_path="keys/0001.json"))

    def test_grep_path(self):
        self.assertBlocked(call("Grep", pattern="answer", path="keys"))

    def test_grep_glob(self):
        self.assertBlocked(call("Grep", pattern="answer", glob="keys/*.json"))

    def test_glob(self):
        self.assertBlocked(call("Glob", pattern="keys/*.json"))

    def test_bash(self):
        self.assertBlocked(call("Bash", command="cat keys/0001.json"))

    def test_powershell(self):
        self.assertBlocked(call("PowerShell", command="Get-Content keys/0001.json"))

    def test_ways_of_writing_the_path(self):
        for path in ("./keys/0001.json", "tutor/keys/0001.json", "/home/x/tutor/keys/0001.json",
                     "keys\\0001.json", "C:\\work\\tutor\\keys\\0001.json", "KEYS/0001.json"):
            with self.subTest(path=path):
                self.assertBlocked(call("Read", file_path=path))

    def test_shell_ways(self):
        for cmd in ("ls keys", "cd keys && cat 0001.json", "cat ./keys/0001.json", "head -n5 keys/*.json",
                    "cat 'keys'/0001.json", 'cat "ke""ys"/0001.json', "cat k\\eys/0001.json",
                    "grep -r answer keys", "cp keys/0001.json drafts/x.json"):
            with self.subTest(cmd=cmd):
                self.assertBlocked(call("Bash", command=cmd))

    def test_other_agents_are_not_the_grader(self):
        for agent in ("grade-reviewer", "quiz-reviewer", "lesson-reviewer", "Explore", "graders", ""):
            with self.subTest(agent=agent):
                self.assertBlocked(call("Read", agent, file_path="keys/0001.json"))


class AllowsTheGrader(unittest.TestCase):
    def test_grader_reads_with_every_tool(self):
        for payload in (
            call("Read", "grader", file_path="keys/0001.json"),
            call("Grep", "grader", pattern="answer", path="keys"),
            call("Glob", "grader", pattern="keys/*.json"),
            call("Bash", "grader", command="cat keys/0001.json"),
            call("PowerShell", "grader", command="Get-Content keys/0001.json"),
        ):
            with self.subTest(tool=payload["tool_name"]):
                self.assertEqual(run_guard(payload)[0], 0)


class AllowsOtherWork(unittest.TestCase):
    def assertAllowed(self, payload):
        code, err = run_guard(payload)
        self.assertEqual(code, 0, f"should allow: {payload}\n{err}")

    def test_other_files(self):
        for path in ("quizzes/0001.json", "MISSION.md", "NOTES.md", "submissions/s1.json",
                     "grades/0001-s1.json", "lessons/intro.html", "drafts/key-draft.json",
                     "learning-records/0001-first-session.md"):
            with self.subTest(path=path):
                self.assertAllowed(call("Read", file_path=path))

    def test_other_commands(self):
        for cmd in ("ls lessons", "ls", "cat quizzes/0001.json", "echo hello", "ls drafts"):
            with self.subTest(cmd=cmd):
                self.assertAllowed(call("Bash", command=cmd))
        self.assertAllowed(call("PowerShell", command="Get-Content quizzes/0001.json"))

    def test_names_that_only_contain_keys(self):
        for path in ("lessons/api-keys.md", "lessons/monkeys.md", "keys_old.md", "notes/keysight.md"):
            with self.subTest(path=path):
                self.assertAllowed(call("Read", file_path=path))

    def test_grep_pattern_may_mention_keys(self):
        self.assertAllowed(call("Grep", pattern="dictionary keys", path="lessons"))

    def test_glob_elsewhere(self):
        self.assertAllowed(call("Glob", pattern="lessons/*.html"))


class Protocol(unittest.TestCase):
    def test_unreadable_input_blocks(self):
        for raw in ("", "not json", "[1, 2]", "null"):
            with self.subTest(raw=raw):
                code, err = run_guard(raw=raw)
                self.assertEqual(code, 2)
                self.assertIn("keys guard", err)

    def test_missing_tool_input_is_allowed(self):
        self.assertEqual(run_guard({"tool_name": "Bash"})[0], 0)


class HookEntry(unittest.TestCase):
    """The settings entry has to start this script in a bench folder, and fail closed."""

    def setUp(self):
        self.entries = json.loads(SETTINGS.read_text())["hooks"]["PreToolUse"]

    def test_entry_covers_the_five_tools_and_blocks_on_failure(self):
        entry = self.entries[0]
        self.assertEqual(set(entry["matcher"].split("|")), {"Read", "Grep", "Glob", "Bash", "PowerShell"})
        hook = entry["hooks"][0]
        self.assertEqual(hook["type"], "command")
        self.assertEqual(hook["onFailure"], "block")

    def test_command_runs_the_script_from_the_project_root(self):
        command = self.entries[0]["hooks"][0]["command"]
        self.assertIn("$CLAUDE_PROJECT_DIR/.claude/hooks/keys_guard.py", command)
        self.assertTrue(GUARD.is_file())

    def test_keys_are_not_guarded_with_a_deny_rule(self):
        deny = json.loads(SETTINGS.read_text()).get("permissions", {}).get("deny", [])
        self.assertEqual([d for d in deny if "keys" in d], [])


if __name__ == "__main__":
    unittest.main()
