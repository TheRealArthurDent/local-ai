# Strata (github.com/Niko1221/Strata) – install path check, 2026-12-13 (not installed)

Sources: README, docs/DOCKER.md, docs/INSTALL.md, release install.sh, HF strata-engine/Qwen4-35B-A3B-Strata.

- Docker: ghcr.io/niko1221/strata:<version>-<flavor>; docs show 0.2.20-cuda13 (desktop app is 0.2.30). Compose file tools/docker/compose/docker-compose.nvidia.yml. Runs as root inside the container. Env FAMILY/MODEL/API_KEY, port 8080.
- Headless Linux: release install.sh (download, then `sh install.sh`), installs to ~/.local/share/strata, link in ~/.local/bin, no sudo, verifies SHA-256 + signed feed. Then `strata launch --family qwen --model <q> --yes --no-tui`; `strata launch --plan` shows a fit plan before downloading.
- API: OpenAI-compatible at http://127.0.0.1:8080/v1 (also Anthropic-compatible); Bearer key required; /health open.
- GPU: RTX 20/30/40/50 listed; RTX 3060 named as tested with cuda13 and cuda12 images. cuda13 needs driver >= 580 (we have 620.70.10). sm_86 not named explicitly.
- Qwen4-35B-A3B Compact pack: 11.49 GB (.strata) + required lookup table Qwen4-35B-A3B-PLE-Q4.gguf 11.52 GB (Q8 table 21.76 GB for "plenty of RAM"). Rated for a 12 GiB card; no RAM figure stated. Needs Strata >= 0.2.26; DOCKER.md FAMILY list doesn't name qwen4, so Docker support for Qwen4 unconfirmed (0.2.20 image is older than 0.2.26 -> check for a newer image tag). ~23 GB total should fit 12 GB VRAM + 32 GB RAM.
- Same 11.52 GB lookup-table size as the second shard of unsloth's Qwen4 GGUF (the n-gram embedding).
