# Review record: lesson 0001, How GPUs make transformers fast

Two passes of the lesson-reviewer ran.

**Pass 1 (31 findings).**
- Facts: unsupported claims about Megatron placement, loss scaling and a 7.6x FlashAttention figure; a dead Transformer Engine link; a V100 "near or above" slip; loose "faster GPU" wording.
- Pedagogy: the seven "In short" recaps repeated the summary and pushed the length over; the warm-up referred to a chat the page does not show; the answer positions clustered; one check used a negated stem; the faded task showed no step.
- Alignment: length over budget; the mission was mentioned twice with nothing concrete.
- Design: a filled warning block behind misconception text; the warning color used for two meanings.
- Changed: removed the recaps; softened or removed the unsupported claims; replaced the dead link; fixed the V100 wording; relabeled the warm-up as a prediction; rotated answer positions; rewrote the s6 stem positively; gave the faded task a first step and a stepwise solution; moved misconception boxes to a border-only style; kept the warning color for misconceptions only.

**Pass 2 (17 findings).**
- Facts: the replacement Transformer Engine link was also 404; the "Show the answer" text named option positions that no longer matched the buttons; the GPT-2 speedup lacked its sequence length.
- Pedagogy and alignment: the warm-up previews s5; the page is at the upper end of the length range; some terms are undefined.
- Design: the single narrow column leaves wide margins.
- Changed: the "Show the answer" text now names the answer itself; the 404 link now points to the NVIDIA mixed precision guide; added "at sequence length 1K".
- Not changed: the wide-page layout, the extra definitions and the "Walkthrough" trimming. They are style and length choices, and the length estimate (about 2,700 words, 18 minutes against a 15-minute target) is inside the 0.6 to 1.5 range. The "KV cache saves memory" misconception stays a check distractor, not its own box.
