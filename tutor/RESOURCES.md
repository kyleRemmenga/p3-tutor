# GPUs and Transformers Resources

## Knowledge

- [NVIDIA GPU Performance Background User's Guide](https://docs.nvidia.com/deeplearning/performance/dl-performance-gpu-background/)
  Math-limited versus memory-limited operations, arithmetic intensity and the ops:byte ratio. Use for: deciding what limits a step.
- [NVIDIA matrix multiplication guide](https://docs.nvidia.com/deeplearning/performance/dl-performance-matrix-multiplication/)
  Which matrix shapes are memory-limited and which are math-limited. Use for: batch size and GEMM shape questions.
- [NVIDIA mixed precision training guide](https://docs.nvidia.com/deeplearning/performance/mixed-precision-training/index.html)
  Tensor cores, FP16 training and loss scaling. Use for: lower-precision speedups and their catches.
- [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness (Dao et al.)](https://arxiv.org/abs/2205.14135)
  The tiling method and its measured speedups. Use for: why attention is memory-bound.
- [Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM (Narayanan et al.)](https://arxiv.org/abs/2104.04473)
  Combining data, tensor and pipeline parallelism at scale. Use for: multi-GPU training.
- [KV Caching Explained (Hugging Face community article)](https://huggingface.co/blog/not-lain/kv-caching)
  A code-level view of the KV cache; a community post, so check API details against the official docs. Use for: how caching removes recomputation.
- [How AI inference works (Red Hat)](https://www.redhat.com/en/blog/how-ai-inference-works-clearly-explained)
  KV cache sizing and serving techniques. Use for: the memory cost of long contexts.

## Knowledge: AI agent engineering

- [How tool use works (Claude Platform docs)](https://platform.claude.com/docs/agents-and-tools/tool-use/how-tool-use-works)
  Official description of the tool-use loop and stop reasons. Use for: how the loop works and when it exits.
- [Building effective agents (Anthropic Engineering)](https://anthropic.com/engineering/building-effective-agents)
  Workflows versus agents and when to use each. Use for: choosing an architecture.
- [Build a tool-using agent (Claude Platform docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent)
  Official tutorial that builds the loop in code. Use for: implementing the loop.

## Gaps

- No vetted community found yet for GPU performance or transformer inference.
- No vetted community found yet for testing agent-building skills.
