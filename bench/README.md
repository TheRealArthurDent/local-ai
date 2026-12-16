# Local LLM runtime comparison (deepthought)

Results and recommendation: [RESULTS.md](RESULTS.md).
Benchmarks of llama.cpp, ik_llama.cpp, Ollama, vLLM and Strata on deepthought (RTX 3060 12 GB, Ryzen 7 5700X, 32 GB
RAM), December 2026. Containers run through Ansible as the deploy user (`--limit deepthought`); paths come from
`scripts/env.sh` (override `BENCH_DIR`, `MODELS_DIR`, `ANSIBLE_DIR`, `POWER_METER`, `RESULTS_DIR` as needed).

- `ansible/`: pull-images, bench (llama-bench), serve (any OpenAI-compatible server), build-ik (ik_llama.cpp from
  source), ocr-tesseract
- `containerfiles/`: ik_llama.cpp CUDA image for sm_86 without BuildKit features
- `scripts/`: model downloads (resumable, sha256-checked), run_bench.sh (llama-bench + Shelly wall power + GPU log),
  serve_run.sh / serve_bench.py (TTFT and tokens/s for an HA Assist prompt and a short question, cold and warm), tables
- `fixtures/`: German HA Assist system prompt (158 made-up entities) and requests
- `modelfiles/`: Ollama Modelfiles importing the same GGUF files
- `quality/`: 22 German prompts (documents, everyday questions, HA tool calls), collector, tool-call checker,
  blind-judging anonymizer, prompts and score tables
- `paperless/`: synthetic document generator (OCR/vision, 19 docs × clean/scan/photo) and classification set (38 docs,
  household taxonomy), runners, scorers, score tables
- `results/`: summary tables, image/model inventory

Raw output (runs with power and GPU logs, model answers, transcriptions, blind sheets) is git-ignored and published
per benchmark round as a release asset: December 2026 is `bench-results-2026-12.tar.gz` in the release
[`bench-2026-12`](https://github.com/TheRealArthurDent/local-ai/releases/tag/bench-2026-12).
No model files, no generated images, and nothing from real documents are part of this folder.
