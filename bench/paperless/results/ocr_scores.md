| label | CER median clean / scan / photo | CER mean clean / scan / photo | WER median clean / scan / photo | failures (CER > 0.3) | private CER vs text layer |
|---|---|---|---|---|---|
| vllm-qwen3vl-8b-awq | 0.000 / 0.002 / 0.002 | 0.009 / 0.009 / 0.026 | 0.000 / 0.013 / 0.013 | 0/57 | – |
| llamacpp-qwen3vl-8b | 0.000 / 0.000 / 0.000 | 0.009 / 0.029 / 0.025 | 0.000 / 0.000 / 0.000 | 0/57 | – |
| llamacpp-qwen4-35b | 0.000 / 0.000 / 0.000 | 0.016 / 0.022 / 0.026 | 0.000 / 0.000 / 0.000 | 0/57 | – |
| tesseract | 0.016 / 0.028 / 0.108 | 0.118 / 0.112 / 0.125 | 0.057 / 0.111 / 0.157 | 8/57 | – |
| llamacpp-gemma4-12b | 0.003 / 0.003 / 0.005 | 0.011 / 0.017 / 5.936 | 0.019 / 0.012 / 0.023 | 1/57 | – |

19 synthetic documents per variant. CER = edit distance / reference length after whitespace normalisation (lower is better).
