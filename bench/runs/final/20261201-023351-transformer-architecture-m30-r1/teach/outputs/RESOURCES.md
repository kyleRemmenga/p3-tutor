# Transformers Resources

## Knowledge

- [Paper: "What Language Model Architecture and Pretraining Objective Work Best for Zero-Shot Generalization?" by Wang et al., 2022](https://arxiv.org/abs/2204.05832v1)
  Large controlled comparison of causal decoder, non-causal decoder and encoder-decoder designs. Use for: evidence on when decoder-only or encoder-style visibility wins.
- [Paper: "Generating Wikipedia by Summarizing Long Sequences" by Liu et al., 2018](https://arxiv.org/abs/1801.10198v1)
  Early decoder-only transformer; section 4.2.3 shows the input-separator-output concatenation. Use for: the origin of the "put the input in the prompt" trick and long-input motivation.
- [Paper: "Attention Is All You Need" by Vaswani et al., 2017](https://arxiv.org/abs/1706.03762)
  The original encoder-decoder transformer with cross-attention. Use for: the baseline design and what the encoder and cross-attention did.

## Wisdom (Communities)

- r/MachineLearning and the Hugging Face forums (named in lesson 0001; no URLs checked yet)
  Use for: asking practitioners about architecture choices and getting explanations corrected.

## Gaps

- A verified, citable textbook chapter on encoders, decoders and masking (the d2l.ai page was dropped from lesson 0001 because its section number did not match; find the right page).
