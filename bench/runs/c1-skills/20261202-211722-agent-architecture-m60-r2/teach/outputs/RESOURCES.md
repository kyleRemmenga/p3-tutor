# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on context rot, just-in-time retrieval, compaction, note-taking and sub-agents. Use for: anything about what goes in an agent's context and how to keep it small.
- [Docs: "Context windows" (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official definition of the window, how it accumulates across turns, what happens at the limit. Use for: window sizes (they change, so check), errors, compaction options.
- [Article: "Contextual Retrieval" (Anthropic)](https://www.anthropic.com/research/contextual-retrieval)
  Why chunks lose meaning and how adding context and keyword search cut retrieval failures (the figures are Anthropic's own evaluation). Use for: designing the manual search.

## Wisdom (Communities)

No community has been vetted yet. The learner's own design review is the practice setting for now.

## Gaps

- A vetted community for people building agents, to test design decisions against.
- A source on pricing and prompt caching to turn token budgets into money for the chosen model.
