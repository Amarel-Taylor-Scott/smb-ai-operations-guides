# Daily CPU LLMs, GGUF Quantization, ONNX, and Edge Inference Radar

Verified on 2026-12-25. Running quantized language, speech, and embedding models on standard CPUs, laptops, and $0-GPU servers changes rapidly week to week as SIMD kernels, AVX-512 / NEON packing, Mixture-of-Experts (MoE) CPU offloading, and new GGUF quant formats ship daily.

## Daily zero-key CPU & edge inference feeds (verified HTTP 200)

1. **`ggml-org/llama.cpp` Releases Atom** (`recipes/pulse_gh_llamacpp_releases.json`): multiple builds per week tracking new model architectures, KV-cache quantization (`q8_0`/`q4_0`), prompt caching, and CPU SIMD speedups.
2. **`ollama/ollama` Releases Atom** (`recipes/pulse_gh_ollama_releases.json`): turnkey local packaging and model-runner updates.
3. **`vllm-project/vllm` Releases Atom** (`recipes/pulse_gh_vllm_releases.json`): high-throughput serving updates including CPU/speculative decoding improvements.
4. **`ggml-org/whisper.cpp` Releases Atom** (`recipes/pulse_gh_whispercpp_releases.json`): pure-C++ CPU speech-to-text releases ideal for offline voice-memo workflows.
5. **Hugging Face Trending GGUF & ONNX Models APIs** (`recipes/pulse_hf_gguf_trending.json`, `recipes/pulse_hf_onnx_trending.json`): daily quantized CPU-ready checkpoints (`Q4_K_M`, `IQ4_XS`, `Q5_K_M`, `Q8_0`) and ONNX Runtime edge models.

## Practical CPU LLM sizing & reality-check rules

- **RAM footprint rule of thumb:** At `Q4_K_M`, weights take roughly `0.60 to 0.65 GB per billion active/total parameters` plus KV-cache overhead (`3B -> ~2.2 GB`, `7B-8B -> ~5.0 GB`, `14B -> ~9.5 GB`, `32B -> ~20 GB`).
- **Memory bandwidth is king on CPU:** Token generation speed scales with RAM bandwidth (dual-channel DDR4/DDR5 vs server 8-channel DDR5) far more than raw core count. Pin threads strictly to physical performance cores (never hyperthreads).
- **When to use CPU LLMs vs Cloud APIs:**
  - Use **CPU LLMs / ONNX / whisper.cpp** for offline privacy-locked environments, zero-egress edge devices, deterministic local testing, or tiny classifiers/embeddings.
  - Use **Frontier Cloud APIs or Cloudflare Workers AI** for heavy batch classification, vision QA, complex multi-step reasoning, or latency-sensitive production workflows where local CPU throughput (3 to 15 tok/s) is too slow.
