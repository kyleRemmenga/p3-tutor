# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context, context rot and the attention budget; covers just-in-time retrieval, compaction, note-taking and sub-agents. Use for: what to keep in context and how to manage long tasks.
- [Docs: Context windows (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How the window fills turn by turn, what counts toward it, and what happens at the limit. Use for: the mechanics of context and its limits.
- [Docs: Memory tool (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A client-side file-based memory that persists between sessions. Use for: designing what the assistant saves for each student.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  Retrieval over chunks with embeddings and BM25, and how chunk context improves it. Use for: finding the right page in a long manual.
- [Announcement: "Managing context on the Claude Developer Platform" (Anthropic)](https://www.anthropic.com/news/context-management)
  Context editing and the memory tool introduced together. Use for: the cost and quality argument for clearing old tool results.

## Wisdom (Communities)

- Local: the learner's senior design team and course teaching staff
  Use for: stress-testing the assistant's context plan at design reviews.

## Gaps

- A verified, high-moderation online community for building retrieval and agent systems has not been found yet.
