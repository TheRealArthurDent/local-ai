# Small-model runtime comparison (deepthought, RTX 3060 12 GB), 2026-12-13

## llama-bench
| run | model | test | t/s | ± | args | VRAM peak MiB | GPU W | wall W | s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b-pp512-20261213T131142 | gemma4 12B Q4_K - Medium | pp512 | 1358.2 | 7.0 | `-ngl 99 -p 512 -n 0 -r 480` | 7653 | 167.2 | 269.7 | 186 |
| gemma4-12b-tg128-20261213T131450 | gemma4 12B Q4_K - Medium | tg128 | 40.6 | 0.0 | `-ngl 99 -p 0 -n 128 -r 60` | 7147 | 167.4 | 271.2 | 194 |
| ik-gemma4-12b-pp512-20261213T160926 | gemma4 ?B Q4_K - Medium | pp512 | 1273.3 | 4.8 | `-ngl 99 -p 512 -n 0 -r 450` | 7655 | 167.2 | 275.5 | 186 |
| ik-gemma4-12b-tg128-20261213T161234 | gemma4 ?B Q4_K - Medium | tg128 | 41.1 | 0.0 | `-ngl 99 -p 0 -n 128 -r 60` | 7273 | 167.2 | 275.2 | 192 |
| ik-qwen35-4b-pp512-20261213T155659 | qwen35 4B Q4_K - Medium | pp512 | 3098.9 | 17.8 | `-ngl 99 -p 512 -n 0 -r 1100` | 3349 | 167.5 | 274.5 | 185 |
| ik-qwen35-4b-tg128-20261213T160007 | qwen35 4B Q4_K - Medium | tg128 | 91.9 | 0.2 | `-ngl 99 -p 0 -n 128 -r 130` | 3061 | 167.8 | 275.1 | 185 |
| ik-qwen3vl-8b-pp512-20261213T160314 | qwen3vl 8B Q4_K - Medium | pp512 | 2015.2 | 6.8 | `-ngl 99 -p 512 -n 0 -r 700` | 5027 | 167.8 | 277.1 | 182 |
| ik-qwen3vl-8b-tg128-20261213T160618 | qwen3vl 8B Q4_K - Medium | tg128 | 63.4 | 0.1 | `-ngl 99 -p 0 -n 128 -r 90` | 4799 | 167.7 | 274.4 | 186 |
| qwen35-4b-pp512-20261213T130047 | qwen35 4B Q4_K - Medium | pp512 | 3309.1 | 19.8 | `-ngl 99 -p 512 -n 0 -r 1200` | 3331 | 167.5 | 272.0 | 189 |
| qwen35-4b-tg128-20261213T130359 | qwen35 4B Q4_K - Medium | tg128 | 93.6 | 0.1 | `-ngl 99 -p 0 -n 128 -r 130` | 2939 | 167.6 | 268.9 | 182 |
| qwen3vl-8b-pp512-20261213T134837 | qwen3vl 8B Q4_K - Medium | pp512 | 2120.7 | 7.3 | `-ngl 99 -p 512 -n 0 -r 760` | 5123 | 167.5 | 270.5 | 187 |
| qwen3vl-8b-tg128-20261213T135147 | qwen3vl 8B Q4_K - Medium | tg128 | 63.6 | 0.1 | `-ngl 99 -p 0 -n 128 -r 90` | 4749 | 167.9 | 271.5 | 184 |

## Server (serve_bench.py, medians of 5, cold = nonce in system prompt, warm = same prompt)
| run | HA cold TTFT s | HA warm TTFT s | HA gen t/s | short TTFT s | short gen t/s | HA prompt tok |
|---|---|---|---|---|---|---|
| ik-gemma4-12b | 5.30 | 0.06 | 39.8 | 0.10 | 39.4 | 5548 |
| ik-qwen35-4b | 2.00 | 0.53 | 94.7 | 0.10 | 90.5 | 5420 |
| ik-qwen3vl-8b | 3.29 | 0.04 | 58.9 | 0.06 | 62.7 | 5514 |
| llamacpp-gemma4-12b | 4.93 | 0.37 | 41.3 | 0.15 | 40.1 | 5547 |
| llamacpp-qwen35-4b | 1.86 | 0.08 | 96.5 | 0.12 | 91.7 | 5421 |
| llamacpp-qwen3vl-8b | 3.12 | 0.03 | 58.9 | 0.05 | 62.6 | 5515 |
| ollama-gemma4-12b | 4.78 | 0.37 | 39.9 | 0.15 | 40.0 | 5548 |
| ollama-qwen35-4b | 1.77 | 0.07 | 94.9 | 0.09 | 90.3 | 5420 |
| ollama-qwen3vl-8b | 3.16 | 0.04 | 59.0 | 0.05 | 63.0 | 5515 |
