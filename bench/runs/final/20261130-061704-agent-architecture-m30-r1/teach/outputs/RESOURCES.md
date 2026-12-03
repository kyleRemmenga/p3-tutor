# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context, context rot, attention budget, just-in-time retrieval, compaction, tool-result clearing, note-taking and sub-agents. Use for: anything about what an agent keeps in context and why.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how turns accumulate, overflow, compaction and clearing. Use for: how the window fills and what it costs.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A file-based memory the app stores and the model reads and writes through tool calls. Use for: what survives between sessions and who runs the storage.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://anthropic.com/research/contextual-retrieval)
  Chunking manuals, embeddings, BM25 and adding context to each chunk. Use for: finding the right page in a long manual.

## Wisdom (Communities)

- None added yet; the learner has not been asked about communities. Candidate to check before suggesting: a university makerspace or student AI club.

## Gaps

- A beginner-level, high-trust source on retrieval basics (embeddings, top-k) that is not tied to one vendor.
