# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, Sep 2025)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on what goes into an agent's context, context rot, compaction, note-taking and just-in-time retrieval. Use for: any decision about what the assistant keeps in context.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official explanation of what counts toward the window, how it grows each turn, and what happens when it is full. Use for: token and cost questions.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How file-based memory persists between sessions, and who runs it (your application). Use for: designing what the assistant saves between visits.
- [Article: "LLM Powered Autonomous Agents" by Lilian Weng (2023)](https://lilianweng.github.io/posts/2023-06-23-agent)
  Classic overview of agent components, including short-term and long-term (retrieval) memory. Use for: the vocabulary of agent memory.

## Wisdom (Communities)

## Gaps

- No community chosen yet for testing agent designs; to find one in a later lesson.
