# Notes

I know about the motivation for transformers and their evolution. I don't know a ton about the math especially the linear algebra.

## Quiz 0001 (submission s1)

- Open misconception M1: thinks attention reads one word at a time and only remembers the previous word. Attention is every word looking at every other word at once.
- Counting looks: answered 8 instead of 16 for 4 words all looking at all 4 (n x n). Not yet tied to the grid idea.
- Knows word order changes meaning, but did not say why a transformer needs it added (it sees all words at once, so no built-in order).
- Next: build the all-at-once picture with a concrete 4-word grid, then position, then the linear algebra.
