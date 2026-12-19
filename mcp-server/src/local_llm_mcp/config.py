"""Settings, from LOCAL_LLM_* environment variables (set by the wrapper that starts the server)."""

import os
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Config:
    # Ollama's base URL: the host's loopback on deepthought itself, the reverse proxy elsewhere
    url: str = "http://127.0.0.1:11434"
    # Bearer token for the reverse proxy; none for the loopback
    token: str | None = None
    model: str = "qwen4-35b-a3b"
    # CA bundle for https; None uses the system's
    ca_file: str | None = None
    # The only directories vision may read files from; empty means no file access at all
    allowed_dirs: tuple[Path, ...] = ()
    # Wake-on-LAN of the LLM host when it doesn't answer; no MAC, no waking
    wol_mac: str | None = None
    wol_broadcast: str = "255.255.255.255"
    wol_port: int = 9
    # Seconds to wait for the host to come up after the magic packet, and between checks
    wake_timeout: float = 180
    poll_interval: float = 5
    # Seconds a single request may take: a cold start loads the model first, an OCR page takes up to a minute
    request_timeout: float = 600
    # Number of extra attempts after the first one when Ollama answers 502/503/504 or the connection fails
    retries: int = 2
    # Seconds to wait before the first retry; doubles for every further retry (1.0, 2.0, 4.0, ...)
    retry_delay: float = 1.0
    max_file_bytes: int = 25 * 1024 * 1024
    pdf_dpi: int = 150
    max_pdf_pages: int = 20
    max_batch_items: int = 500

    @classmethod
    def from_env(cls, env: Mapping[str, str] = os.environ) -> "Config":
        def get(name: str) -> str | None:
            value = env.get(f"LOCAL_LLM_{name}", "").strip()
            return value or None

        settings: dict = {}
        if url := get("URL"):
            settings["url"] = url.rstrip("/")
        for name, key in (("TOKEN", "token"), ("MODEL", "model"), ("CA_FILE", "ca_file"),
                          ("WOL_MAC", "wol_mac"), ("WOL_BROADCAST", "wol_broadcast")):
            if value := get(name):
                settings[key] = value
        for name, key in (("WAKE_TIMEOUT", "wake_timeout"), ("REQUEST_TIMEOUT", "request_timeout"),
                          ("RETRY_DELAY", "retry_delay")):
            if value := get(name):
                settings[key] = float(value)
        if value := get("RETRIES"):
            settings["retries"] = int(value)
        if dirs := get("ALLOWED_DIRS"):
            settings["allowed_dirs"] = tuple(Path(d) for d in dirs.split(os.pathsep) if d)
        return cls(**settings)
