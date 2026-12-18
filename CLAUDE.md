# local-ai – the local LLM stack on deepthought

LLM runtimes as Docker containers on `deepthought` (192.168.1.8, Debian 13 trixie, amd64, RTX 3060 12 GB, Ryzen 7
5700X, 32 GB RAM) for Paperless-ngx (vision OCR, classification) and Home Assistant (voice). See README.md.

## State of the repo

- The runtime comparison (Ollama, llama.cpp, ik_llama.cpp, Strata, vLLM) is done; the user chose **Ollama with
  Qwen4-35B-A3B** as the single model for voice, OCR and classification (2026-12-15).
- **Deployment is Ansible**: `ansible/deploy.yaml` with the role `ollama` downloads the pinned model files
  (checked by sha256) to `/var/lib/local-ai/models`, writes the Modelfiles to `/etc/docker/ollama/modelfiles`,
  copies `ollama/docker-compose.yaml` and runs it as project `ollama`, then runs `ollama create` for a new model or a
  changed Modelfile. `tests/test_ollama_compose.py` keeps compose file and role defaults in line.
- **infrastructure provides the host**: inventory, NVIDIA driver and Container Toolkit (GPU in containers through CDI,
  `--device nvidia.com/gpu=all`, no Vulkan/GL), Docker, the `claude` user with Remote Control. Without infrastructure's
  bootstrap on the host, this stack doesn't start.

## Hosts

| Host | Purpose |
| --- | --- |
| `deepthought` (192.168.1.8) | Test host, the PC for local LLMs. Claude rolls out, downloads models and benchmarks here itself. |

`raspi` and `dungeon` are production and not part of this repo. A shared `PreToolUse` guard from homelab-engineering
(installed into `~/.claude`) blocks risky actions; don't work around a block, hand the user the command instead.

`deploy.yaml` needs no `--limit` (one host), but the shared guard blocks `ansible-playbook` without it, so Claude
passes `--limit deepthought`.

## Rules

- This repo is public: no security-relevant details (exposure, access control, weaknesses) in code, comments,
  commits, PRs or issues. Those go to the private homelab-security repo.
- A model file is pinned by Hugging Face revision and sha256 in the role's defaults; a split GGUF needs its
  directory in the Modelfile's `FROM`, not its first shard.
- Models and test documents never enter the repo (`.gitignore` covers `*.gguf`, `*.safetensors`, `bench/data/`).
  Test documents from Paperless stay on deepthought and are deleted after the comparison.
- Container images are pinned and updated by Renovate; prefer Docker Hub (release dates for Renovate's
  `minimumReleaseAge`). Self-built images get no `minimumReleaseAge`.
- deepthought is shared by several sessions: use a separate git worktree per session.

## Layout

- `ollama/docker-compose.yaml` – the stack; image pinned by tag and digest, updated by Renovate
- `ansible/` – `deploy.yaml`, `inventory/hosts.yaml`, `requirements.yaml`, the role `roles/ollama` and its Molecule
  scenario `molecule/default/` (no Docker daemon, no downloads: it checks files, directories and Modelfiles)
- `mcp-server/` – the MCP server `local-llm` (Python package `local_llm_mcp`): Claude sessions in the home network
  hand work to Ollama through it (generate, extract, vision, batch, status; Wake-on-LAN of deepthought).
  infrastructure's `claude_agent` role installs it on the Claude hosts.
- `tests/` – pytest tests (compose file, MCP server, rulesets, repo settings, repo hygiene)

## Commands

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/pre-commit install
(cd ansible && ../.venv/bin/ansible-galaxy collection install -r requirements.yaml)
.venv/bin/pytest tests                                  # unit tests
(cd ansible && ../.venv/bin/molecule test)             # role test in a trixie container, needs Docker
(cd ansible && ../.venv/bin/ansible-lint --strict)     # must report 0 findings (CI blocks)
(cd ansible && ../.venv/bin/ansible-playbook deploy.yaml --limit deepthought --check --diff)
.venv/bin/pre-commit run --all-files                    # whitespace, YAML, gitleaks, renovate config, actionlint
```

CI runs on every PR: unit tests (`tests.yaml`), Ansible lint and Molecule (`ansible.yaml`), codespell, zizmor
(`zizmor.yaml`, workflow lint in the version of its pre-commit hook) and reviewdog (misspell, actionlint, yamllint,
markdownlint). Required checks for `main` are in `.github/rulesets/`; a required job must run on every PR (no `paths`
filter), or `tests/test_rulesets.py` fails.

## Conventions

- Commit messages: conventional style (`feat:`, `fix:`, `test:`, `chore:`), referencing issues (`Refs #1`).
- Never commit or push to `main`. Branch off `main` and open a PR into `main`; the user merges.
- Work test-driven, unless something speaks against it (then say why). Documentation and benchmark results get no
  tests.
- YAML files use the `.yaml` extension, not `.yml`, unless a tool requires a fixed name.
- Everything in the repo is written in English, even when the user chats in German.

When writing or changing the Ansible role, follow the shared `ansible-role` skill (installed from
homelab-engineering).

## Working with the user

- Before changing code, give a short plan summary (what, which files, how tested).
- Answer in the language of the user's message (German or English); the repo itself stays English.
- Whenever a task would benefit from a skill you don't have, say so.
