# Review record: lesson 0001, context and memory (O3)

Two review passes ran. The loop stopped after the second pass, which still ended with findings (27).

## Pass 1 (33 findings)
- **Facts:** the cost rule ignored caching and output billing; two unsourced sentences; one unsupported feedback claim; a redirecting link. Changed: rule reworded as input tokens summed over calls, unsourced sentences cut, link moved to claude.com/blog/context-management.
- **Figures vs text:** Figure 1 contradicted the misconception box; Figure 2 caption said "four-call"; the section 4 timeline disagreed with the section 2 table. Changed: Figure 1 labelled so the program appends the output; captions and timeline fixed.
- **Pedagogy:** sections 3, 5 and 6 lacked example and walk-through (PREFERENCES.md order); undefined terms; correct option mostly in position C and often longest. Changed: added examples and walk-throughs, defined system prompt, tool definitions and session, reordered and balanced options.
- **Alignment:** quiz 0002 repeated the lesson's practice. Changed: quiz and key rewritten with new scenarios; opening win narrowed.
- **Design:** filled red misconception blocks and blue recaps, narrow column, long code lines. Changed: outlined boxes with a coloured left border, column widened to 46rem, code lines shortened, `role="list"` added.

## Pass 2 (27 findings)
- Fixed: removed the 50-vs-20 documents claim and the unsourced "higher rate" and tokenisation claims; Figure 1 and 2 captions; the call 5 stem now says call 4 ended in a tool request; memory-tool feedback wording; sub-agents cut to one sentence; section 4 now has example and walk-through headings; the community note replaced by a team task; a sorting check added to practice; the stale-note tension resolved by calling saved facts hints to re-check.
- Not changed, with reasons: per-section "In short" boxes and the closing summary overlap (the summary-writer step requires both); Figure 2 keeps its filled zone and the label/bar overlap (schematic, caption says so); no two-column layout (the template is single column); the faded task still fades steps 2 to 5 together; the lesson still assumes the model-asks-program-acts split from the agent loop, which quiz 0001 has not yet confirmed.
