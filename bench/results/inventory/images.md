# Runtime images (looked up on 2026-12-13, pulled later through Ansible)

| Runtime | Image:tag | Digest (index) | Notes |
| --- | --- | --- | --- |
| Ollama | ollama/ollama:0.40.22 (= latest) | sha256:d7edb5650ebf7aff… (Docker Hub, truncated by API) | GitHub release v0.40.22, 2026-12-05 |
| llama.cpp server | ghcr.io/ggml-org/llama.cpp:server-cuda-b13235 (= server-cuda) | sha256:e36af9f4b2da432c19593c89b6f2dae927e031752a4adb4febc401a0631e0390 | also server-cuda13-b13235: sha256:161f5b266bc4968d4d538e06c9944330cc2b9e11a6cea67b45516ab4df27fb1f |
| llama.cpp full (llama-bench) | ghcr.io/ggml-org/llama.cpp:full-cuda-b13235 (= full-cuda) | sha256:bd9c82dcb876b6a16d05d306348fbcfec5f8177836f6695c60b498380f0ad248 | full-cuda13-b13235: sha256:9f9a011de680eb7f6845d8dd90d97f0f9d7e7fc92c469125b9f375c03f5500ef |
| vLLM | vllm/vllm-openai:v0.35.0 | sha256:626d4b152473e627bf5e90e91e4e37a654e9e3701c27926e89acec55a6cc3c56 | release 2026-12-08 |
| ik_llama.cpp | ghcr.io/ikawrakow/ik-llama-cpp:cu12-full-5325 / cu12-server-5325 (also cu13-*-5325) | cu12-full: sha256:0cde7a02f05cd4d7e119ef58b6f9f203c4834b605fe363edd8088f1ed3ed6cb6, cu12-server: sha256:f2aaf0adf6a2f4a2533c334bd1e1fccd10e30dae97e2254db6e8ab973045e7da | prebuilt CUDA images exist; no source build needed. Containerfile builds 86-real by default |
