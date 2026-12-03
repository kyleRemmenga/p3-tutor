# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on context as a finite resource: context rot, just-in-time vs up-front retrieval, compaction, structured note-taking, sub-agents. Use for: any decision about what an agent keeps in context.
- [Docs: Context windows (Claude Developer Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official definition of the context window, what counts toward it, how turns accumulate, context rot. Use for: what the window holds and why long runs cost more.
- [Docs: Memory tool (Claude Developer Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How a file-based memory tool works: the model requests file operations, your application runs them and owns the storage. Use for: designing memory between sessions.
- [Announcement: Managing context on the Claude Developer Platform (Anthropic)](https://www.anthropic.com/news/context-management)
  Context editing and the memory tool, with Anthropic's reported evaluation gains. Use for: a short overview of clearing stale tool results and saving notes.
- [Paper: "Lost in the Middle: How Language Models Use Long Contexts" (Liu et al., TACL 2024)](https://aclanthology.org/2024.tacl-1.9/)
  Peer-reviewed evidence that models use information in the middle of a long input worse than at the start or end. Use for: why more context is not always better.

## Wisdom (Communities)

- No community has been vetted yet for this topic.

## Gaps

- A vetted community for people building small agents on a budget (to be found in a later session).
- A beginner-level source on retrieval over long documents (chunking, embeddings, ranking); the next lesson on retrieval will need one.
