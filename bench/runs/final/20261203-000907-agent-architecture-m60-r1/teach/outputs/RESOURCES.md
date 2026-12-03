# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, compaction, note-taking, sub-agents, just-in-time retrieval. Use for: deciding what an agent keeps in context and how it handles long tasks.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how it grows each turn, what happens at the limit, compaction and context editing. Use for: token budgeting and cost per request.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Client-side file memory under /memories, its commands, the multi-session pattern, security and size advice. Use for: designing what the assistant saves between sessions.
- [Survey: "Retrieval-Augmented Generation for Natural Language Processing: A Survey" (arXiv)](https://arxiv.org/pdf/2407.13193)
  Overview of retrieval pipelines, including chunking and embeddings. Use for: background on retrieval and the chunk-size trade-off.

## Wisdom (Communities)

- Local: the team's faculty advisor and the makerspace staff
  Use for: real questions students ask and which manual pages answer them, to test retrieval against.

## Gaps

- No vetted public community with strong moderation for agent design was found yet; add one when the learner wants it.
