"""The MCP server local-llm: tools that hand work to the local Ollama (deepthought) instead of the cloud."""

import base64
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import anyio
import httpx
from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.mcpserver.exceptions import ToolError

from . import files
from .config import Config
from .ollama import Ollama, Sleep, Wake
from .schema import problems
from .wol import send_magic_packet

RenderPdf = Callable[[Path, int, int, int], list[bytes]]

INSTRUCTIONS = """\
Hands work to the home lab's local LLM ({model} on Ollama, one GPU, German and English). Use it for data that must
not leave the house (documents, mails, personal notes) and for bulk work where a mid-size model is good enough:
classifying, summarizing, extracting fields, OCR of scans. Keep planning, code and reviews to yourself.
Limits: a context of 8192 tokens per request (prompt plus answer), one request at a time, about 40 tokens/s;
the first request after a while loads the model (up to a minute), and a sleeping host is woken first (about a
minute more). Files for vision are read only from: {dirs}."""


def create_server(
    config: Config,
    *,
    transport: httpx.AsyncBaseTransport | None = None,
    wake: Wake = send_magic_packet,
    render_pdf: RenderPdf | None = None,
    sleep: Sleep = anyio.sleep,
) -> MCPServer:
    ollama = Ollama(config, wake=wake, transport=transport, sleep=sleep)
    render = render_pdf or files.render_pdf
    server = MCPServer(
        "local-llm",
        # Claude Code keeps the server's stderr in its MCP logs: no per-call messages there
        log_level="WARNING",
        instructions=INSTRUCTIONS.format(
            model=config.model, dirs=", ".join(str(d) for d in config.allowed_dirs) or "nowhere (file access off)"
        ),
    )

    async def awake() -> bool:
        _, woke = await ollama.ensure_awake()
        return woke

    async def extract_json(prompt: str, schema: dict[str, Any], system: str | None) -> Any:
        """Asks for JSON in the schema; one retry when the answer doesn't parse or doesn't match."""
        issues: list[str] = []
        for _ in range(2):
            answer = await ollama.chat(prompt, system=system, schema=schema)
            try:
                value = json.loads(answer)
            except json.JSONDecodeError:
                issues = ["the answer is not valid JSON"]
                continue
            issues = problems(value, schema)
            if not issues:
                return value
        raise ToolError(f"The model's answer didn't match the schema after a retry: {'; '.join(issues[:5])}")

    @server.tool()
    async def generate(
        prompt: str,
        system: str | None = None,
        think: bool = False,
        max_tokens: int | None = None,
    ) -> str:
        """Run one prompt on the local LLM and return its answer as text.

        system: optional system prompt. think: let the model reason first (slower, sometimes better; the reasoning
        is not returned). max_tokens: cap on the answer's length.
        """
        await awake()
        return await ollama.chat(prompt, system=system, think=think, max_tokens=max_tokens)

    @server.tool()
    async def extract(
        text: str,
        schema: dict[str, Any],
        instructions: str | None = None,
    ) -> dict[str, Any]:
        """Extract structured data from text: returns JSON that follows the given JSON Schema (top-level object).

        Ollama constrains the output to the schema; an answer that still doesn't parse or match is retried once.
        instructions: what to extract and how (e.g. "dates as YYYY-MM-DD"); the default asks for the schema's fields.
        """
        await awake()
        prompt = (instructions or "Extract the data described by the JSON schema from the text below.") + \
            "\n\n" + text
        value = await extract_json(prompt, schema, None)
        if not isinstance(value, dict):
            raise ToolError("extract needs a schema whose top level is an object.")
        return value

    @server.tool()
    async def vision(
        path: str,
        ctx: Context,
        prompt: str = "Transcribe all text on this page exactly, in reading order, as Markdown. Output only the text.",
        first_page: int = 1,
        last_page: int | None = None,
    ) -> str:
        """Run the local vision model on an image (PNG, JPEG, WebP) or the pages of a PDF: OCR, descriptions.

        path: a file below the allowed directories. prompt: the task per image (default: transcribe the text).
        first_page/last_page: the pages of a PDF (1-based; at most 20 per call). Takes 10-40 s per page.
        """
        file = files.resolve_allowed(path, config.allowed_dirs, config.max_file_bytes)
        if file.suffix.lower() == ".pdf":
            if first_page < 1 or (last_page is not None and last_page < first_page):
                raise ToolError("Pages are 1-based, and last_page must not come before first_page.")
            last = min(last_page or first_page + config.max_pdf_pages - 1, first_page + config.max_pdf_pages - 1)
            pages = await anyio.to_thread.run_sync(render, file, first_page, last, config.pdf_dpi)
            if not pages:
                raise ToolError(f"{file.name} has no page {first_page}.")
        else:
            pages = [file.read_bytes()]
        await awake()
        if len(pages) == 1 and file.suffix.lower() != ".pdf":
            return await ollama.chat(prompt, images=[base64.b64encode(pages[0]).decode()])
        results = []
        for number, page in enumerate(pages, start=first_page):
            await ctx.report_progress(number - first_page, len(pages), f"page {number}")
            answer = await ollama.chat(prompt, images=[base64.b64encode(page).decode()])
            results.append(f"--- page {number} ---\n{answer}")
        await ctx.report_progress(len(pages), len(pages))
        return "\n\n".join(results)

    @server.tool()
    async def batch(
        items: list[str],
        prompt: str,
        ctx: Context,
        system: str | None = None,
        schema: dict[str, Any] | None = None,
    ) -> list[dict[str, Any]]:
        """Run the same task over many inputs, one after another, e.g. classify or summarize 100 texts.

        Each request is prompt + blank line + item. With schema (JSON Schema), each output is JSON following it.
        Returns one entry per item, in order: {index, output} or {index, error}; a failed item doesn't stop the rest.
        """
        if len(items) > config.max_batch_items:
            raise ToolError(f"A batch takes at most {config.max_batch_items} items.")
        await awake()
        results: list[dict[str, Any]] = []
        for index, item in enumerate(items):
            await ctx.report_progress(index, len(items))
            request = f"{prompt}\n\n{item}"
            try:
                if schema is None:
                    output: Any = await ollama.chat(request, system=system)
                else:
                    output = await extract_json(request, schema, system)
                results.append({"index": index, "output": output})
            except ToolError as exc:
                results.append({"index": index, "error": _ollama_detail(str(exc))})
        await ctx.report_progress(len(items), len(items))
        return results

    @server.tool()
    async def status(wake: bool = False) -> dict[str, Any]:
        """Whether the local LLM is reachable, its Ollama version, and whether the model is loaded in the GPU.

        wake: wake the host by Wake-on-LAN if it sleeps (otherwise this only looks).
        """
        woke = False
        if wake:
            version, woke = await ollama.ensure_awake()
        else:
            version = await ollama.version()
        if version is None:
            return {"reachable": False, "version": None, "model": config.model, "model_loaded": False, "woke": False}
        loaded = await ollama.loaded_models()
        return {
            "reachable": True,
            "version": version,
            "model": config.model,
            "model_loaded": any(name.split(":")[0] == config.model for name in loaded),
            "woke": woke,
        }

    return server


def _ollama_detail(message: str) -> str:
    """The error text Ollama sent, without the HTTP prefix."""
    head, sep, detail = message.partition(": ")
    return detail if sep and head.startswith("Ollama answered HTTP") else message
