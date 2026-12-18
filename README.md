# local-ai

The local LLM stack of the home lab, on `deepthought`: a PC with an NVIDIA RTX 3060 (12 GB VRAM), a Ryzen 7 5700X
and 32 GB RAM, running Debian 13 (trixie). It serves two consumers on the home network:

- **Paperless-ngx** ([private-cloud](https://github.com/TheRealArthurDent/private-cloud)): vision OCR of poor scans,
  and suggestions for title, tags, correspondent and document type.
- **Home Assistant** ([smart-home](https://github.com/TheRealArthurDent/smart-home)): the voice assistant
  (conversation agent, later speech-to-text and text-to-speech).

Paperless needs quality, the voice assistant needs a short time to the first token.

## How it fits together

- [infrastructure](https://github.com/TheRealArthurDent/infrastructure) sets up the host: inventory, NVIDIA driver
  and Container Toolkit (GPU in containers through CDI, `--device nvidia.com/gpu=all`), Docker, and the `claude` user.
- This repo holds the LLM stack: Ollama as a container, deployed by an Ansible role with a Molecule test, like
  smart-home and private-cloud.
- smart-home and private-cloud only hold the connection to deepthought (Home Assistant integration, Paperless
  settings).
- Models live on deepthought's SSD and are not backed up: they can be downloaded again at any time.

## State

**Ollama with Qwen4-35B-A3B** serves voice, OCR and classification, chosen after comparing runtimes and models on
the real hardware. The runtimes in the comparison:

| Runtime | Why it is in the comparison |
| --- | --- |
| Ollama | Convenience reference, Home Assistant has an integration for it |
| llama.cpp (`llama-server`) | The base of Ollama, every knob for offloading MoE experts to RAM |
| ik_llama.cpp | Fork with faster CPU offload of MoE experts |
| Strata | Engine for large MoE models on small GPUs |
| vLLM | Fast with many parallel requests (Paperless batches); the model must fit into VRAM |

The comparison measures speed (time to first token with Home Assistant's real system prompt, tokens per second, time
per OCR page, VRAM and RAM, power at the wall) and quality, separately: quality depends mostly on model and
quantization, speed on the runtime. Quality is scored against Paperless documents that are already classified,
and by a blind LLM-as-a-judge rating of OCR transcripts and free answers in German. The results and the
recommendation land in this repo.

## Deployment

```sh
cd ansible
ansible-galaxy collection install -r requirements.yaml
ansible-playbook deploy.yaml --check --diff
ansible-playbook deploy.yaml
```

The role downloads the model files (about 36 GB) once, checks them by sha256, and creates the model in Ollama.
Ollama listens on port 11434 of the host's loopback; clients in the network use
`https://ollama.<host>` through infrastructure's reverse proxy (its network `siz` must exist first).

## Delegating work from Claude

[`mcp-server/`](mcp-server/README.md) holds `local-llm`, an MCP server through which Claude Code sessions in the home
network use Ollama for work that should stay in the house or is bulk work: text, JSON extraction, vision/OCR and
batches. It wakes deepthought by Wake-on-LAN when needed. infrastructure's `claude_agent` role installs it.

## Development

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/pre-commit install
.venv/bin/pytest tests
.venv/bin/pre-commit run --all-files
```

GitHub settings (rulesets in `.github/rulesets/`, repository settings in `.github/repo-settings.json`) are applied
with `github-settings.sh apply` from
[homelab-engineering](https://github.com/TheRealArthurDent/homelab-engineering).
