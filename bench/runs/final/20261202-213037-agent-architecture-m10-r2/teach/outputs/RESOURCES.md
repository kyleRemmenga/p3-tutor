# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, Sep 29, 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, compaction, structured note-taking. Use for: what to keep in context, what to save outside it, how an agent finds information.
- [Docs: "Context windows" (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how history accumulates turn by turn, compaction. Use for: how the context window works in practice and how it grows.
- [Docs: "Memory tool" (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A file-based memory directory the application runs on the model's behalf, to carry notes across conversations. Use for: designing what the assistant saves between sessions.

## Wisdom (Communities)

- None added yet. Learner has not been asked about communities.

## Gaps

- A beginner-level source on retrieval over long documents (chunking, search), for the "find the right page in a manual" part of the mission.
