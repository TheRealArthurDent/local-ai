# local-ai – the local LLM stack on deepthought

LLM runtimes as Docker containers on `deepthought` (192.168.1.8, Debian 13 trixie, amd64, RTX 3060 12 GB, Ryzen 7
5700X, 32 GB RAM) for Paperless-ngx (vision OCR, classification) and Home Assistant (voice). See README.md.

## State of the repo

- Phase 2: runtime and model comparison (Ollama, llama.cpp, ik_llama.cpp, Strata, vLLM). Speed and quality are
  measured separately; the result is a report with a recommendation, and the user decides.
- After the decision: an Ansible role with a Compose file and a Molecule test deploys the chosen runtime, like
  smart-home and private-cloud.
- **infrastructure provides the host**: inventory, NVIDIA driver and Container Toolkit (GPU in containers through CDI,
  `--device nvidia.com/gpu=all`, no Vulkan/GL), Docker, the `claude` user with Remote Control. Without infrastructure's
  bootstrap on the host, this stack doesn't start.

## Hosts

| Host | Purpose |
| --- | --- |
| `deepthought` (192.168.1.8) | Test host, the PC for local LLMs. Claude rolls out, downloads models and benchmarks here itself. |

`raspi` and `dungeon` are production and not part of this repo. A shared `PreToolUse` guard from homelab-engineering
(installed into `~/.claude`) blocks risky actions; don't work around a block, hand the user the command instead.

## Rules

- This repo is public: no security-relevant details (exposure, access control, weaknesses) in code, comments,
  commits, PRs or issues. Those go to the private homelab-security repo.
- Models and test documents never enter the repo (`.gitignore` covers `*.gguf`, `*.safetensors`, `bench/data/`).
  Test documents from Paperless stay on deepthought and are deleted after the comparison.
- Container images are pinned and updated by Renovate; prefer Docker Hub (release dates for Renovate's
  `minimumReleaseAge`). Self-built images get no `minimumReleaseAge`.
- deepthought is shared by several sessions: use a separate git worktree per session.

## Commands

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/pre-commit install
.venv/bin/pytest tests                                  # unit tests
.venv/bin/pre-commit run --all-files                    # whitespace, YAML, gitleaks, renovate config, actionlint
```

CI runs on every PR: unit tests (`tests.yaml`), codespell, zizmor (`zizmor.yaml`, workflow lint in the version of its
pre-commit hook) and reviewdog (misspell, actionlint, yamllint, markdownlint). Required checks for `main` are in
`.github/rulesets/`; a required job must run on every PR (no `paths` filter), or `tests/test_rulesets.py` fails.

## Conventions

- Commit messages: conventional style (`feat:`, `fix:`, `test:`, `chore:`), referencing issues (`Refs #1`).
- Never commit or push to `main`. Branch off `main` and open a PR into `main`; the user merges.
- Work test-driven, unless something speaks against it (then say why). Documentation and benchmark results get no
  tests.
- YAML files use the `.yaml` extension, not `.yml`, unless a tool requires a fixed name.
- Everything in the repo is written in English, even when the user chats in German.

## Working with the user

- Before changing code, give a short plan summary (what, which files, how tested).
- Answer in the language of the user's message (German or English); the repo itself stays English.
- Whenever a task would benefit from a skill you don't have, say so.
