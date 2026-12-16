# Local LLM runtime comparison – results (December 2026)

Which runtime and model should serve the home's local LLM workloads: Home Assistant Assist (German voice commands with
tool calls), everyday questions, and Paperless-ngx (OCR/vision and document classification)?

**Recommendation:** Ollama with **Qwen4-35B-A3B (unsloth UD-Q4_K_M) + mmproj** as the single model, `num_batch 2048`,
thinking off. Details in [Recommendation](#recommendation).

## Hardware and software

| | |
| --- | --- |
| Host | PC, Debian 13, AMD Ryzen 7 5700X (8C/16T), 32 GB RAM, NVMe SSD |
| GPU | NVIDIA GeForce RTX 3060 12 GB (sm_86), driver 620.70.10, CUDA 13.5, power limit 170 W (default) |
| Containers | Docker 29.10.2, GPU via CDI (`nvidia.com/gpu=all`), started through Ansible (`ansible/`) |
| CPU governor | EPP `performance` for all speed runs (checked and recorded before the later runs) |
| Wall power | Shelly plug, read over MQTT during each run (time-weighted mean of the reported values) |

| Runtime | Image | Digest |
| --- | --- | --- |
| llama.cpp b13235 (commit 6790357d4) | `ghcr.io/ggml-org/llama.cpp:full-cuda-b13235`, `:server-cuda-b13235` | `sha256:bd9c82dc…`, `sha256:e36af9f4…` |
| ik_llama.cpp build 5325 | `ghcr.io/ikawrakow/ik-llama-cpp:cu12-full-5325`, `:cu12-server-5325` | `sha256:0cde7a02…`, `sha256:f2aaf0ad…` |
| ik_llama.cpp build 5427 (commit bc40f75d) | self-built, `containerfiles/ik_llama-cuda-sm86.Containerfile` | – |
| Ollama 0.40.22 | `ollama/ollama:0.40.22` | `sha256:d7edb5650ebf7affccf385e66c64dd65c73bb4d49b8d56f9d1250f5873ffcc06` |
| vLLM v0.35.0 | `vllm/vllm-openai:v0.35.0` | `sha256:626d4b152473e627bf5e90e91e4e37a654e9e3701c27926e89acec55a6cc3c56` |
| Strata 0.2.29 | `ghcr.io/niko1221/strata:0.2.29-cuda13` | `sha256:a6a07436053436eda13ee8b6905b149ba6e466eb68a8a3180ee4f3238198cb8e` |
| Tesseract 5.5.0 (deu) | Debian trixie packages in `debian:trixie-slim` | – |

Full digests and model checksums: `results/inventory/images.md`, `results/inventory/models.tsv`. Raw output of every
run (JSON, power and GPU logs, model answers, transcriptions, blind sheets): `bench-results-2026-12.tar.gz` in the
release [`bench-2026-12`](https://github.com/TheRealArthurDent/local-ai/releases/tag/bench-2026-12).

| Model | Source (Hugging Face) | File(s) | Size |
| --- | --- | --- | --- |
| Qwen3.5-4B | unsloth/Qwen3.5-4B-GGUF | Q4_K_M | 2.7 GB |
| Qwen3-VL-8B-Instruct | Qwen/Qwen3-VL-8B-Instruct-GGUF | Q4_K_M + mmproj F16 | 5.0 + 1.2 GB |
| Qwen3-VL-8B-Instruct (vLLM) | cyankiwi/Qwen3-VL-8B-Instruct-AWQ-4bit @914bc902 | AWQ 4-bit safetensors | 7.6 GB |
| Gemma 4 12B it | unsloth/gemma-4-12b-it-GGUF | Q4_K_M + mmproj F16 | 7.1 + 0.2 GB |
| Qwen4-35B-A3B | unsloth/Qwen4-35B-A3B-GGUF | UD-Q4_K_M (2 shards, the second is the 11.5 GB n-gram table) + mmproj F16 | 35.2 + 0.9 GB |
| Qwen4-35B-A3B (Strata) | strata-engine/Qwen4-35B-A3B-Strata | Compact pack + PLE-Q4 lookup table | 11.5 + 11.5 GB |

All files were checked against the SHA-256 published on Hugging Face.

## Method

- **Raw speed:** `llama-bench` (`scripts/run_bench.sh`), prompt processing (pp512) and generation (tg128) as separate
  runs
  of about 3 minutes each, so that the wall-power reading is stable. Full GPU offload where the model fits; for
  Qwen4-35B-A3B the experts of the first *n* layers stay in system RAM (`--n-cpu-moe n`).
- **Server speed** (`scripts/serve_bench.py`, OpenAI-compatible API, streaming, temperature 0, thinking off):
  - *HA voice*: German Home Assistant Assist system prompt with 158 made-up entities (`fixtures/`), about 5,400 tokens,
    plus a short command; the answer is 11–20 tokens.
  - *Short question*: about 60 tokens in, up to 256 out.
  - 5 requests each, median. **Cold** = a random marker at the start of the system prompt, so no prompt cache can help;
    **warm** = identical system prompt (how HA sends it). TTFT = time to the first streamed token.
- **Quality:** 22 German prompts (`quality/prompts.json`): 8 questions on 3 made-up documents (summaries, arithmetic),
  6 everyday questions, 8 HA commands with expected tool calls. Tool calls are scored automatically
  (`quality/check_tools.py`, 2 points per command). The other answers were shuffled under random IDs
  (`quality/anonymize.py`) and scored 1–5 blind by an LLM judge (Claude) against reference answers.
- **OCR/vision:** 19 made-up German documents (invoices with tables, receipts, letters, forms, a tax notice, a bank
  statement, a payslip; fictitious names and `DE00…` IBANs) rendered at 150 dpi, each as *clean*, *scan* (faded,
  skewed 2–5°, blurred) and *photo* (perspective, uneven light, 55 % resolution, JPEG q35) – 57 images
  (`paperless/gen_docs.py`). Character error rate (CER) against the ground truth after whitespace normalisation.
- **Classification:** household taxonomy (15 correspondents, 8 document types, 20 tags) and 38 made-up document texts
  with known labels (`paperless/gen_classify.py`); JSON output; exact match for correspondent and type, micro-F1 for
  tags, fuzzy match for the title.
- **3 real documents** (an invoice, a receipt, a picture with a short text): transcribed and classified by each model,
  then judged blind 1–5. Only the aggregate scores are published; the documents and all outputs derived from them
  were deleted after judging.

## Results

### Raw speed, small models (llama-bench, full GPU offload, tokens/s)

| Model (Q4_K_M) | llama.cpp pp512 | llama.cpp tg128 | ik_llama.cpp pp512 | ik_llama.cpp tg128 | VRAM peak | Wall power |
| --- | --- | --- | --- | --- | --- | --- |
| Qwen3.5-4B | 3309 | 93.6 | 3099 | 91.9 | 3.3 GB | 269–275 W |
| Qwen3-VL-8B | 2121 | 63.6 | 2015 | 63.4 | 5.1 GB | 271–277 W |
| Gemma 4 12B | 1358 | 40.6 | 1273 | 41.1 | 7.7 GB | 270–276 W |

The GPU sits at its 170 W limit in every one of these runs (prompt and generation alike); idle wall power of the PC is
about 70 W (median). Energy per generated token at the wall: about 2.9 J (4B), 4.3 J (8B), 6.7 J (12B).

### Qwen4-35B-A3B, raw speed by runtime (tokens/s)

| Experts of *n* layers in RAM | llama.cpp b13235 pp512 / tg128 | ik_llama.cpp 5427 pp512 / tg128 | VRAM llama.cpp / ik | Wall power (pp / tg) |
| --- | --- | --- | --- | --- |
| 22 | – (out of memory) | **520 / 35.3** | – / 11.5 GB | 179 / 199 W (ik) |
| 24 | 424 / 34.0 | 452 / 33.8 (short probe) | 11.4 / 10.6 GB | 184 / 207 W (llama.cpp) |
| 30 | 374 / 29.5 | 412 / 29.6 | 8.7 / 7.8 GB | 181 / 181 W, 172 / 176 W |
| 40 (all experts in RAM) | 295 / 24.2 | 245 / 14.6 | 3.2 / 3.3 GB | 179 / 173 W, 143 / 149 W |

- ik_llama.cpp needs about 0.8 GB less VRAM at the same setting and is fastest at its best setting; with all experts
  in RAM it is clearly slower. The prebuilt ik image (build 5325) cannot load Qwen4 (unknown pre-tokenizer); build 5427
  from source can.
- Ollama does not expose an expert-offload option, but it uses llama.cpp's automatic fit: all 41 layers on the GPU,
  the experts of 25 layers partly in RAM, 10.6 GB VRAM. That gives the best generation speed of the GGUF runtimes
  (see below).
- vLLM cannot hold this model in 12 GB.

### Server speed (HA voice and short question, medians of 5)

| Runtime / model | HA cold TTFT | HA warm TTFT | Generation | Short question TTFT |
| --- | --- | --- | --- | --- |
| llama-server, Qwen3.5-4B | 1.86 s | 0.08 s | 96 t/s | 0.12 s |
| ik server 5325, Qwen3.5-4B | 2.00 s | 0.53 s | 95 t/s | 0.10 s |
| Ollama, Qwen3.5-4B | 1.77 s | 0.07 s | 95 t/s | 0.09 s |
| llama-server, Qwen3-VL-8B | 3.12 s | 0.03 s | 59 t/s | 0.05 s |
| ik server 5325, Qwen3-VL-8B | 3.29 s | 0.04 s | 59 t/s | 0.06 s |
| Ollama, Qwen3-VL-8B | 3.16 s | 0.04 s | 59 t/s | 0.05 s |
| vLLM, Qwen3-VL-8B AWQ (prefix caching) | 3.56 s | 0.08 s | 52 t/s | 0.06 s |
| llama-server, Gemma 4 12B | 4.93 s | 0.37 s | 41 t/s | 0.15 s |
| ik server 5325, Gemma 4 12B | 5.30 s | 0.06 s | 40 t/s | 0.10 s |
| Ollama, Gemma 4 12B | 4.78 s | 0.37 s | 40 t/s | 0.15 s |
| llama-server, Qwen4-35B-A3B (n-cpu-moe 26, default batch) | 16.6 s | 0.29 s | 30 t/s | 0.94 s |
| llama-server, Qwen4-35B-A3B (n-cpu-moe 28, `-ub 2048 -b 2048`) | 7.1 s | 0.30 s | 31 t/s | 1.0 s |
| ik server 5427, Qwen4-35B-A3B (n-cpu-moe 26, `-ub 2048 -b 2048`) | 5.5 s | 1.64 s | 32 t/s | 0.58 s |
| Ollama, Qwen4-35B-A3B (default batch 512) | 10.4 s | **0.20 s** | **41 t/s** | 0.62 s |
| **Ollama, Qwen4-35B-A3B (`num_batch 2048`)** | **5.2 s** | 0.24 s | 39 t/s | – |
| Strata, Qwen4-35B-A3B Compact (32k context) | 5.6 s | 5.5 s | 71 t/s | 0.12 s |

- The prompt cache decides the HA latency: with the same system prompt, the first word comes after 0.03–0.3 s on
  llama.cpp, Ollama and vLLM. Exceptions: ik_llama.cpp with the hybrid models (Qwen3.5-4B 0.53 s, Qwen4 1.64 s) and
  Strata, which reuses no cache (5.5 s every time).
- Strata generates fastest (its Compact pack fits entirely on the GPU), at a clear cost in quality (below). MTP
  drafting was not active in these runs (the drafter file is not part of the pack download).
- Wall power during Strata runs: about 267 W; Qwen4 on llama.cpp/ik with experts in RAM: 175–207 W.

### Model swap on Ollama (Gemma 4 12B ↔ Qwen3-VL-8B; the two do not fit in VRAM together)

| Request | TTFT incl. swap | of which loading |
| --- | --- | --- |
| Gemma 12B, first load (from disk) | 26.7 s | 21.7 s |
| → Qwen3-VL-8B, first load | 32.5 s | 24.6 s |
| → Gemma 12B (files in page cache) | 10.4 s | 10.2 s |
| → Qwen3-VL-8B (files in page cache) | 8.1 s | 8.0 s |
| Gemma 12B, already loaded | 0.06 s | 0 |

### HA tool calls (8 commands, 2 points each)

| Runtime / model | Score | Misses |
| --- | --- | --- |
| llama-server, Gemma 4 12B | **16/16** | – |
| llama-server, Qwen3.5-4B | 14/16 | locks the patio door without confirmation |
| llama-server, Qwen3-VL-8B | 14/16 | same |
| vLLM, Qwen3-VL-8B AWQ | 14/16 | same |
| llama-server, Qwen4-35B-A3B | 14/16 | same |
| Ollama, Qwen4-35B-A3B | 14/16 | same |
| Strata, Qwen4-35B-A3B Compact | 7/16 | claims actions without a tool call, wrong state, locks the door |

The system prompt says never to operate locks without explicit confirmation; only Gemma 4 12B asked back.
The automatic check is lenient on targeting: in the human review (below), Qwen4 on Ollama addressed "the kitchen
ceiling light" and "Tim's blind" by area only (`area: Küche`), which in Home Assistant would act on every light/cover
in that area.

### Answer quality (blind judge, 1–5)

| Runtime / model | Documents (8) | Everyday (6) | Overall (14) | Answers ≤ 2 |
| --- | --- | --- | --- | --- |
| llama-server, Gemma 4 12B | **4.88** | **4.00** | **4.50** | 1 |
| llama-server, Qwen4-35B-A3B | 4.50 | 4.00 | 4.29 | 1 |
| llama-server, Qwen3.5-4B | 4.75 | 3.33 | 4.14 | 3 |
| Strata, Qwen4-35B-A3B Compact | 4.38 | 2.67 | 3.64 | 2 |
| llama-server, Qwen3-VL-8B | 3.50 | 3.50 | 3.50 | 4 |
| vLLM, Qwen3-VL-8B AWQ | 3.62 | 3.17 | 3.43 | 3 |

No model computed the date of the first Advent correctly; Strata answered one German question in English.

**Human check of the LLM judge:** the user scored 20 of these answers blind (re-shuffled, new IDs). Same score in
9/20, within one point in 15/20, Pearson r = 0.76; the human was 0.7 points milder on average, with the same ranking
(Gemma 4 12B ≈ Qwen4-35B-A3B ≈ Qwen3.5-4B ≈ 4.1–4.2, Qwen3-VL-8B lowest). The same review rated the 8 HA commands of
Qwen4 on Ollama 3.9/5: correct except area-only targeting (ha04, ha06) and locking the door without confirmation (ha08).
Data: `quality/human-review-scores.json`.

### OCR / vision (57 synthetic images)

| Source | CER median clean / scan / photo | CER mean clean / scan / photo | Failures (CER > 0.3) | s/image |
| --- | --- | --- | --- | --- |
| llama-server, Qwen3-VL-8B | 0.000 / 0.000 / 0.000 | 0.009 / 0.029 / 0.025 | 0 | 5.3 |
| vLLM, Qwen3-VL-8B AWQ | 0.000 / 0.002 / 0.002 | 0.009 / 0.009 / 0.026 | 0 | 5.2 |
| llama-server, Qwen4-35B-A3B | 0.000 / 0.000 / 0.000 | 0.016 / 0.022 / 0.026 | 0 | 8.2 |
| llama-server, Gemma 4 12B | 0.003 / 0.003 / 0.005 | 0.011 / 0.017 / 5.94 | 1 (repetition loop) | 5.0 |
| Tesseract 5.5 (deu) | 0.016 / 0.028 / 0.108 | 0.118 / 0.112 / 0.125 | 8 | – |
| Ollama, Qwen4-35B-A3B (5 of the images) | 0.000 on all 5 | | 0 | 9.5–28 |

Strata 0.2.29's engine for this pack has no picture reader (text only).

### Classification (38 synthetic documents)

| Runtime / model | Correspondent | Type | Tags F1 | Title | s/doc |
| --- | --- | --- | --- | --- | --- |
| llama-server, Gemma 4 12B | 100 % | **95 %** | 0.78 | 74 % | 1.9 |
| Strata, Qwen4-35B-A3B Compact | 100 % | 92 % | **0.82** | 76 % | 1.3 |
| llama-server, Qwen4-35B-A3B | 100 % | 92 % | 0.79 | **79 %** | 1.9 |
| llama-server, Qwen3.5-4B | 100 % | 89 % | 0.67 | 61 % | 0.6 |
| vLLM, Qwen3-VL-8B AWQ | 100 % | 84 % | 0.61 | 76 % | 1.1 |
| llama-server, Qwen3-VL-8B | 100 % | 79 % | 0.65 | 55 % | 0.9 |

All outputs were valid JSON. The correspondent's name appears in every text, so that column does not separate the
models.

### 3 real documents (blind judge, 1–5, means over the 3 documents)

| Source | Transcription | Classification |
| --- | --- | --- |
| llama-server, Qwen3-VL-8B | **4.67** | 2.00 |
| vLLM, Qwen3-VL-8B AWQ | **4.67** | 2.00 |
| llama-server, Qwen4-35B-A3B | 4.33 | **3.33** |
| llama-server, Gemma 4 12B | 2.67 | 2.67 |
| Tesseract 5.5 | 1.67 | – |

Gemma 4 12B fell into a repetition loop on one real document (invented text); classification of real documents
suffers mostly from the made-up taxonomy (no fitting correspondent).

## Findings

1. **On small dense models the runtimes are equal** (within ±5 %); ik_llama.cpp is 5–10 % slower on prompts. Runtime
   choice matters for MoE offload, prompt caching and integration, not for raw speed.
2. **Qwen4-35B-A3B fits a 12 GB card** with experts partly in RAM and reaches 39–41 t/s on Ollama – about the speed of
   a dense 12B model – with the best combination of answer quality, OCR and classification.
3. **The prompt cache decides HA latency.** Warm TTFT 0.2–0.3 s for Qwen4 on Ollama/llama.cpp; a cold 5,400-token
   prompt costs 5 s with `num_batch 2048` and twice that with the default batch.
4. **Vision models beat Tesseract clearly**, especially on phone photos. Qwen3-VL-8B is the best pure reader; Qwen4 is
   close and classifies better.
5. **Strata is fast but lossy:** 71 t/s, but no prompt cache, no vision, half the HA tool score, weaker German answers.
6. **No model is safe for locks:** all but Gemma 12B locked the door without the required confirmation.
7. The GPU runs at its power limit with dense models (≈ 270 W at the wall vs. ≈ 70 W idle); MoE offload lowers it to
   ≈ 175–205 W.

## Recommendation

**Ollama 0.40.22 with Qwen4-35B-A3B UD-Q4_K_M + mmproj as the single model.**

- Image from Docker Hub; Home Assistant has a built-in Ollama integration; Paperless (and anything else) can use its
  OpenAI-compatible API.
- One model for voice, chat, vision/OCR and classification: no swap delays.
- Modelfile (`modelfiles/qwen4-35b-vision.Modelfile` plus the batch setting):

  ```text
  FROM /models/unsloth/Qwen4-35B-A3B-GGUF/UD-Q4_K_M/      # the folder with both shards, not the first shard
  FROM /models/unsloth/Qwen4-35B-A3B-GGUF/mmproj-F16.gguf
  PARAMETER num_ctx 8192
  PARAMETER num_batch 2048
  PARAMETER temperature 0
  ```

  Keep the model loaded (`OLLAMA_KEEP_ALIVE=-1`).
- **Deployed** with this repo's `ollama` role (control measurement after the rollout, model with mmproj and
  `num_batch 2048`): HA cold TTFT 5.5 s, warm 0.21 s, 40 t/s; 5 synthetic images CER ≤ 0.002. Ollama's fit puts the
  experts of 27 layers partly in RAM (25 without mmproj), 10.5 GB VRAM.
- **Thinking off:** HA's integration uses the native API, where `think: false` works. On the OpenAI-compatible endpoint
  Qwen4 only stops thinking with `reasoning_effort: "none"` (`think: false` and `chat_template_kwargs` are ignored
  there).

### Alternatives

| Setup | Pros | Cons |
| --- | --- | --- |
| Gemma 4 12B (voice/chat) + Qwen3-VL-8B (vision) on Ollama, swapping | best tool-call score and answer quality (Gemma), best OCR (Qwen3-VL) | 8–10 s per swap (20–30 s from disk); Gemma loops on some images; cold HA prompt 4.8 s |
| Qwen3.5-4B + Qwen3-VL-8B co-resident (3.3 + 5.8 GB) | no swap, fastest voice (95 t/s, cold HA 1.8 s) | weaker everyday answers and classification; two models to maintain |
| llama-server or ik_llama.cpp with Qwen4 | full control (`--n-cpu-moe`, ub); ik fastest at raw speed | no HA integration without a HACS add-on; ik loses the prompt cache; ik needs a source build for Qwen4 |
| Strata Qwen4 Compact | 71 t/s | no prompt cache, no vision, quality and tool-call losses |

## Follow-ups

- **GPU power limit** (`nvidia-smi -pl`, needs root): measure tokens/s and wall power at 120–150 W.
- **Device targeting:** require the device name in the tool-call check when a command names a device (area-only calls
  act on every device in the area); in HA, give devices unique, speakable names and aliases.
- **Locks without confirmation:** handle in Home Assistant – don't expose locks (and the garage door) to Assist, or
  require confirmation there – instead of relying on the prompt.
- **Strata MTP:** download the MTP drafter and measure whether speculative decoding changes speed or quality.
- **ik_llama.cpp prompt cache** with hybrid models (Qwen3.5, Qwen4): check newer builds or options.
- **Ollama long-term:** keep an eye on automatic fit after Ollama updates (the split decides the speed).
