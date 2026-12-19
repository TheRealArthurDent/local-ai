"""Ollama's chat API, and waking the host it runs on.

Nothing here logs prompts or answers: they may come from private documents.
"""

import ssl
import time
from collections.abc import Callable
from typing import Any

import anyio
import httpx
from mcp.server.mcpserver.exceptions import ToolError

from .config import Config

Wake = Callable[[str, str, int], None]
Sleep = Callable[[float], Any]

# A sleeping host doesn't see every magic packet: send another this often while it stays silent
RESEND_INTERVAL = 30
PROBE_TIMEOUT = 5
# Statuses worth trying again: the reverse proxy or Ollama is starting, overloaded or busy
RETRY_STATUSES = (502, 503, 504)


class Ollama:
    def __init__(
        self,
        config: Config,
        wake: Wake,
        transport: httpx.AsyncBaseTransport | None = None,
        sleep: Sleep = anyio.sleep,
    ):
        self.config = config
        self.wake = wake
        self.transport = transport
        self.sleep = sleep

    def _client(self, timeout: float) -> httpx.AsyncClient:
        headers = {"Authorization": f"Bearer {self.config.token}"} if self.config.token else {}
        return httpx.AsyncClient(
            base_url=self.config.url,
            headers=headers,
            timeout=httpx.Timeout(timeout, connect=PROBE_TIMEOUT),
            verify=ssl.create_default_context(cafile=self.config.ca_file),
            transport=self.transport,
        )

    async def version(self) -> str | None:
        """Ollama's version, or None while it is down or starting. A refused request is an error, not sleep."""
        try:
            async with self._client(PROBE_TIMEOUT) as client:
                response = await client.get("/api/version")
        except httpx.TransportError:
            return None
        if response.status_code in (401, 403):
            raise ToolError(
                f"{self.config.url} refused the request (HTTP {response.status_code}): check LOCAL_LLM_TOKEN "
                "and whether this host may use it."
            )
        if response.status_code != 200:
            # The reverse proxy answers 502 while Ollama itself is still starting
            return None
        return response.json().get("version")

    async def ensure_awake(self) -> tuple[str, bool]:
        """Ollama's version and whether the host had to be woken. Wakes it by Wake-on-LAN when it doesn't answer."""
        if (version := await self.version()) is not None:
            return version, False
        if not self.config.wol_mac:
            raise ToolError(f"{self.config.url} is not reachable, and no LOCAL_LLM_WOL_MAC is set to wake it.")
        start = time.monotonic()
        last_sent = None
        while True:
            now = time.monotonic()
            if last_sent is None or now - last_sent >= RESEND_INTERVAL:
                self.wake(self.config.wol_mac, self.config.wol_broadcast, self.config.wol_port)
                last_sent = now
            if now - start >= self.config.wake_timeout:
                raise ToolError(
                    f"{self.config.url} did not come up within {self.config.wake_timeout:.0f} s after Wake-on-LAN."
                )
            await anyio.sleep(self.config.poll_interval)
            if (version := await self.version()) is not None:
                return version, True

    async def loaded_models(self) -> list[str]:
        async with self._client(PROBE_TIMEOUT) as client:
            response = await client.get("/api/ps")
        self._raise_for_error(response)
        return [m.get("name", "") for m in response.json().get("models", [])]

    async def chat(
        self,
        prompt: str,
        *,
        system: str | None = None,
        images: list[str] | None = None,
        think: bool = False,
        schema: dict[str, Any] | None = None,
        max_tokens: int | None = None,
    ) -> str:
        """One chat turn, not streamed; returns the answer without the model's thinking.

        Retried when Ollama answers 502/503/504 or the connection fails (not for other errors or timeouts).
        """
        user: dict[str, Any] = {"role": "user", "content": prompt}
        if images:
            user["images"] = images
        body: dict[str, Any] = {
            "model": self.config.model,
            "messages": ([{"role": "system", "content": system}] if system else []) + [user],
            "stream": False,
            "think": think,
        }
        if schema is not None:
            body["format"] = schema
        if max_tokens:
            body["options"] = {"num_predict": max_tokens}
        attempts = 1 + self.config.retries
        delay = self.config.retry_delay
        for attempt in range(attempts):
            try:
                async with self._client(self.config.request_timeout) as client:
                    response = await client.post("/api/chat", json=body)
            except httpx.TimeoutException as exc:
                raise ToolError(f"Ollama did not answer within {self.config.request_timeout:.0f} s.") from exc
            except httpx.TransportError as exc:
                if attempt + 1 >= attempts:
                    raise ToolError(f"Ollama is not reachable: {type(exc).__name__}") from exc
            else:
                if response.status_code == 200:
                    return response.json().get("message", {}).get("content", "")
                if response.status_code not in RETRY_STATUSES or attempt + 1 >= attempts:
                    self._raise_for_error(response)
            await self.sleep(delay)
            delay *= 2
        raise ToolError(f"Ollama answered HTTP {response.status_code} after {attempts} attempts.")

    @staticmethod
    def _raise_for_error(response: httpx.Response) -> None:
        if response.status_code == 200:
            return
        try:
            detail = response.json().get("error", "")
        except ValueError:
            detail = ""
        raise ToolError(f"Ollama answered HTTP {response.status_code}{': ' + detail if detail else ''}")
