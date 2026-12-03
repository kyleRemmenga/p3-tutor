# Agent architecture Resources

## Knowledge

- [Effective context engineering for AI agents (Anthropic engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, trimming, summarizing, just-in-time retrieval, note-taking. Use for: what to keep in context and why.
- [Context windows (Claude docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How the window counts input, output, thinking and tool use. Use for: current window sizes and overflow behavior; check before budgeting.
- [Memory tool (Claude docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory the application implements, exposed to the model as a tool. Use for: designing notes across sessions.
- [Using agent memory (Claude docs)](https://platform.claude.com/docs/en/managed-agents/memory)
  Why sessions start fresh and how memory stores persist. Use for: the session versus memory distinction.
- [Contextual Retrieval (Anthropic)](https://www.anthropic.com/engineering/contextual-retrieval?utm_source=tldrai)
  Chunking, embeddings, BM25 and contextual chunks, with reported failure-rate results. Use for: designing manual search.

## Wisdom (Communities)

- None verified yet. Your design review is the current place to test choices.

## Gaps

- A moderated community link for agent builders that was opened and checked.
