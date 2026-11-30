# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for context as a finite resource, context rot, compaction, structured note-taking, just-in-time retrieval and subagents. Use for: what to keep in context, what to save outside it, and how an agent finds information.
- [Docs: "Context windows" (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official definition of the context window, what counts toward it, how it grows turn by turn, and the server-side tools that manage it. Use for: exact facts about the window and token counting.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  Explains chunking documents for retrieval, why a bare chunk loses meaning, and how adding context to each chunk cut retrieval failures. Use for: finding the right page in a long manual.

## Wisdom (Communities)

- None added yet. Riley has not said whether they want communities; to be proposed at the end of a later lesson.

## Gaps

- A beginner-level walkthrough of calling a model from Python with a message list (needed before O-level work on tool definitions).
