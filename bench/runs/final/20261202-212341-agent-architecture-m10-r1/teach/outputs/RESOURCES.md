# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, Sep 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite attention budget, context rot, compaction, tool-result clearing, note-taking memory, just-in-time vs up-front retrieval. Use for: any decision about what the assistant keeps in context, saves, or retrieves.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window (system prompt, messages, tool results, tool definitions), how history accumulates each turn, context rot. Use for: estimating token use and cost per request.

## Wisdom (Communities)

None chosen yet. Ask the learner whether they want a community before listing one.

## Gaps

- A high-trust source on retrieval over long documents (chunking, search quality) for the manuals.
