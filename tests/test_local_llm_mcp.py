"""The MCP server local-llm (mcp-server/): Claude sessions in the home network hand work to deepthought's Ollama.

Ollama is mocked with httpx.MockTransport; the server is driven in-process through the MCP client.
"""

import base64
import json
import logging
import shutil
import socket
from pathlib import Path

import httpx
import pytest
from mcp import Client

from local_llm_mcp.config import Config
from local_llm_mcp.files import render_pdf
from local_llm_mcp.server import create_server
from local_llm_mcp.wol import magic_packet, send_magic_packet

pytestmark = pytest.mark.anyio

CANARY = "LEAKCANARY-7f3a"


@pytest.fixture
def anyio_backend():
    return "asyncio"


class FakeOllama:
    """Answers like Ollama. `down` requests to /api/version fail like a host that is switched off."""

    def __init__(self, replies=None, down=0, version_status=200):
        self.replies = list(replies or ["ok"])
        self.down = down
        self.version_status = version_status
        self.requests = []
        self.loaded = ["qwen4-35b-a3b:latest"]

    def handler(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        if request.url.path == "/api/version":
            if self.down > 0:
                self.down -= 1
                raise httpx.ConnectError("unreachable", request=request)
            if self.version_status != 200:
                return httpx.Response(self.version_status, text="nope")
            return httpx.Response(200, json={"version": "0.40.22"})
        if request.url.path == "/api/ps":
            return httpx.Response(200, json={"models": [{"name": n} for n in self.loaded]})
        if request.url.path == "/api/chat":
            reply = self.replies.pop(0) if len(self.replies) > 1 else self.replies[0]
            if isinstance(reply, Exception):
                raise reply
            if isinstance(reply, httpx.Response):
                return reply
            return httpx.Response(200, json={"message": {"role": "assistant", "content": reply}, "done": True})
        return httpx.Response(404)

    def chat_bodies(self):
        return [json.loads(r.content) for r in self.requests if r.url.path == "/api/chat"]


class FakeWol:
    def __init__(self):
        self.calls = []

    def __call__(self, mac, broadcast, port):
        self.calls.append((mac, broadcast, port))


def server(fake, wol=None, renderer=None, sleep=None, **config):
    config.setdefault("poll_interval", 0.001)
    config.setdefault("wake_timeout", 1)
    kwargs = {}
    if sleep is not None:
        kwargs["sleep"] = sleep
    return create_server(
        Config(**config),
        transport=httpx.MockTransport(fake.handler),
        wake=wol or FakeWol(),
        render_pdf=renderer,
        **kwargs,
    )


def text(result):
    assert not result.is_error, result.content
    return result.content[0].text


def error(result):
    assert result.is_error
    return result.content[0].text


# --- generate


async def test_generate_sends_one_chat_request_without_thinking():
    fake = FakeOllama(replies=["Hallo"])
    async with Client(server(fake)) as client:
        result = await client.call_tool("generate", {"prompt": "Sag hallo", "system": "Antworte kurz"})
    assert text(result) == "Hallo"
    (body,) = fake.chat_bodies()
    assert body["model"] == "qwen4-35b-a3b"
    assert body["stream"] is False
    assert body["think"] is False
    assert body["messages"] == [
        {"role": "system", "content": "Antworte kurz"},
        {"role": "user", "content": "Sag hallo"},
    ]


async def test_generate_can_think_and_limit_the_answer():
    fake = FakeOllama()
    async with Client(server(fake)) as client:
        await client.call_tool("generate", {"prompt": "x", "think": True, "max_tokens": 50})
    (body,) = fake.chat_bodies()
    assert body["think"] is True
    assert body["options"] == {"num_predict": 50}
    assert [m["role"] for m in body["messages"]] == ["user"]


async def test_the_token_goes_into_the_authorization_header():
    fake = FakeOllama()
    async with Client(server(fake, url="https://ollama.example", token="secret-token")) as client:
        await client.call_tool("generate", {"prompt": "x"})
    assert fake.requests
    assert all(r.headers["authorization"] == "Bearer secret-token" for r in fake.requests)
    assert all(str(r.url).startswith("https://ollama.example/") for r in fake.requests)


async def test_without_a_token_no_authorization_header_is_sent():
    fake = FakeOllama()
    async with Client(server(fake)) as client:
        await client.call_tool("generate", {"prompt": "x"})
    assert all("authorization" not in r.headers for r in fake.requests)


async def test_an_error_of_ollama_reaches_the_caller():
    fake = FakeOllama(replies=[httpx.Response(500, json={"error": "model runner crashed"})])
    async with Client(server(fake)) as client:
        result = await client.call_tool("generate", {"prompt": "x"})
    assert "model runner crashed" in error(result)


async def test_prompts_and_answers_are_never_logged(caplog):
    caplog.set_level(logging.DEBUG)
    fake = FakeOllama(replies=[f"answer {CANARY}"])
    async with Client(server(fake)) as client:
        await client.call_tool("generate", {"prompt": f"prompt {CANARY}", "system": CANARY})
        await client.call_tool("generate", {"prompt": f"prompt {CANARY}"})
    assert CANARY not in caplog.text


# --- retries


class RecordingSleep:
    """Records the delays chat() waits between attempts, without really waiting."""

    def __init__(self):
        self.calls = []

    async def __call__(self, seconds):
        self.calls.append(seconds)


async def test_a_502_is_retried_and_then_succeeds():
    fake = FakeOllama(replies=[httpx.Response(502), httpx.Response(503), "nach drei Versuchen"])
    sleep = RecordingSleep()
    async with Client(server(fake, sleep=sleep)) as client:
        result = await client.call_tool("generate", {"prompt": "x"})
    assert text(result) == "nach drei Versuchen"
    assert len(fake.chat_bodies()) == 3
    assert sleep.calls == [1.0, 2.0]


async def test_a_connection_error_is_retried_and_then_succeeds():
    fake = FakeOllama(replies=[httpx.ConnectError("unreachable"), "trotz Fehler"])
    sleep = RecordingSleep()
    async with Client(server(fake, sleep=sleep)) as client:
        result = await client.call_tool("generate", {"prompt": "x"})
    assert text(result) == "trotz Fehler"
    assert len(fake.chat_bodies()) == 2
    assert sleep.calls == [1.0]


async def test_the_retries_are_configurable_and_stop_with_the_last_error():
    fake = FakeOllama(replies=[httpx.Response(504, json={"error": "gateway timeout"})])
    sleep = RecordingSleep()
    async with Client(server(fake, retries=3, retry_delay=0.5, sleep=sleep)) as client:
        result = await client.call_tool("generate", {"prompt": "x"})
    assert "HTTP 504" in error(result)
    assert len(fake.chat_bodies()) == 4  # first attempt plus three retries
    assert sleep.calls == [0.5, 1.0, 2.0]


async def test_zero_retries_stops_after_the_first_attempt():
    fake = FakeOllama(replies=[httpx.Response(503)])
    sleep = RecordingSleep()
    async with Client(server(fake, retries=0, sleep=sleep)) as client:
        result = await client.call_tool("generate", {"prompt": "x"})
    assert "HTTP 503" in error(result)
    assert len(fake.chat_bodies()) == 1
    assert sleep.calls == []


@pytest.mark.parametrize("status", [400, 404, 500])
async def test_other_http_errors_are_not_retried(status):
    fake = FakeOllama(replies=[httpx.Response(status, json={"error": "nope"})])
    sleep = RecordingSleep()
    async with Client(server(fake, sleep=sleep)) as client:
        result = await client.call_tool("generate", {"prompt": "x"})
    assert f"HTTP {status}" in error(result)
    assert len(fake.chat_bodies()) == 1
    assert sleep.calls == []


async def test_timeouts_are_not_retried():
    fake = FakeOllama(replies=[httpx.ReadTimeout("too slow")])
    sleep = RecordingSleep()
    async with Client(server(fake, sleep=sleep)) as client:
        result = await client.call_tool("generate", {"prompt": "x"})
    assert "did not answer within" in error(result)
    assert len(fake.chat_bodies()) == 1
    assert sleep.calls == []


async def test_a_host_that_stays_down_fails_after_all_attempts():
    """A connection error during the chat request itself, not the wake probe, fails only after every attempt."""
    fake = FakeOllama(replies=[httpx.ConnectError("connection refused")] * 3)
    sleep = RecordingSleep()
    async with Client(server(fake, retries=2, sleep=sleep)) as client:
        result = await client.call_tool("generate", {"prompt": "x"})
    assert "not reachable" in error(result)
    assert len(fake.chat_bodies()) == 3
    assert sleep.calls == [1.0, 2.0]


# --- extract


SCHEMA = {
    "type": "object",
    "properties": {"title": {"type": "string"}, "amount": {"type": "number"}},
    "required": ["title", "amount"],
}


async def test_extract_returns_json_matching_the_schema():
    fake = FakeOllama(replies=['{"title": "Rechnung", "amount": 12.5}'])
    async with Client(server(fake)) as client:
        result = await client.call_tool("extract", {"text": "Rechnung über 12,50 €", "schema": SCHEMA})
    assert not result.is_error, result.content
    assert result.structured_content == {"title": "Rechnung", "amount": 12.5}
    (body,) = fake.chat_bodies()
    assert body["format"] == SCHEMA
    assert body["think"] is False
    assert "Rechnung über 12,50 €" in body["messages"][-1]["content"]


async def test_extract_retries_once_on_invalid_output():
    fake = FakeOllama(replies=["not json", '{"title": "A"}', '{"title": "A", "amount": 1}'])
    async with Client(server(fake)) as client:
        result = await client.call_tool("extract", {"text": "x", "schema": SCHEMA})
    assert "amount" in error(result)
    assert len(fake.chat_bodies()) == 2


async def test_extract_succeeds_on_the_retry():
    fake = FakeOllama(replies=["not json", '{"title": "A", "amount": 1}'])
    async with Client(server(fake)) as client:
        result = await client.call_tool("extract", {"text": "x", "schema": SCHEMA})
    assert result.structured_content == {"title": "A", "amount": 1}


# --- vision


PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="
)


@pytest.fixture
def allowed(tmp_path):
    folder = tmp_path / "allowed"
    folder.mkdir()
    return folder


async def test_vision_sends_an_allowed_image(allowed):
    image = allowed / "scan.png"
    image.write_bytes(PNG)
    fake = FakeOllama(replies=["Text der Seite"])
    async with Client(server(fake, allowed_dirs=(allowed,))) as client:
        result = await client.call_tool("vision", {"path": str(image), "prompt": "Transkribiere"})
    assert text(result) == "Text der Seite"
    (body,) = fake.chat_bodies()
    assert body["messages"][-1]["images"] == [base64.b64encode(PNG).decode()]
    assert body["messages"][-1]["content"] == "Transkribiere"


@pytest.mark.parametrize("where", ["outside", "traversal", "symlink"])
async def test_vision_refuses_files_outside_the_allowed_directories(tmp_path, allowed, where):
    outside = tmp_path / "private.png"
    outside.write_bytes(PNG)
    path = {
        "outside": outside,
        "traversal": allowed / ".." / "private.png",
        "symlink": allowed / "link.png",
    }[where]
    if where == "symlink":
        path.symlink_to(outside)
    fake = FakeOllama()
    async with Client(server(fake, allowed_dirs=(allowed,))) as client:
        result = await client.call_tool("vision", {"path": str(path)})
    assert "not in an allowed directory" in error(result)
    assert fake.chat_bodies() == []


async def test_vision_reads_no_files_without_allowed_directories(allowed):
    image = allowed / "scan.png"
    image.write_bytes(PNG)
    fake = FakeOllama()
    async with Client(server(fake)) as client:
        result = await client.call_tool("vision", {"path": str(image)})
    assert "LOCAL_LLM_ALLOWED_DIRS" in error(result)
    assert fake.chat_bodies() == []


async def test_vision_refuses_other_file_types(allowed):
    notes = allowed / "notes.txt"
    notes.write_text("hello")
    fake = FakeOllama()
    async with Client(server(fake, allowed_dirs=(allowed,))) as client:
        result = await client.call_tool("vision", {"path": str(notes)})
    assert "image" in error(result)


async def test_vision_refuses_large_files(allowed):
    image = allowed / "big.png"
    image.write_bytes(PNG + b"\0" * 100)
    fake = FakeOllama()
    async with Client(server(fake, allowed_dirs=(allowed,), max_file_bytes=50)) as client:
        result = await client.call_tool("vision", {"path": str(image)})
    assert "too large" in error(result)


async def test_vision_sends_each_page_of_a_pdf(allowed):
    pdf = allowed / "doc.pdf"
    pdf.write_bytes(b"%PDF-1.4 fake")
    rendered = []

    def renderer(path, first, last, dpi):
        rendered.append((path, first, last, dpi))
        return [PNG, PNG + b"2"]

    fake = FakeOllama(replies=["Seite eins", "Seite zwei"])
    async with Client(server(fake, renderer=renderer, allowed_dirs=(allowed,))) as client:
        result = await client.call_tool("vision", {"path": str(pdf), "first_page": 2, "last_page": 3})
    assert rendered == [(pdf.resolve(), 2, 3, 150)]
    assert text(result) == "--- page 2 ---\nSeite eins\n\n--- page 3 ---\nSeite zwei"
    images = [body["messages"][-1]["images"] for body in fake.chat_bodies()]
    assert images == [[base64.b64encode(PNG).decode()], [base64.b64encode(PNG + b"2").decode()]]


async def test_vision_caps_the_pages_of_a_pdf(allowed):
    pdf = allowed / "doc.pdf"
    pdf.write_bytes(b"%PDF-1.4 fake")
    rendered = []

    def renderer(path, first, last, dpi):
        rendered.append((first, last))
        return [PNG]

    fake = FakeOllama()
    async with Client(server(fake, renderer=renderer, allowed_dirs=(allowed,), max_pdf_pages=5)) as client:
        await client.call_tool("vision", {"path": str(pdf)})
    assert rendered == [(1, 5)]


# --- batch


async def test_batch_runs_every_item_in_order_and_keeps_going_after_an_error():
    fake = FakeOllama(replies=["eins", httpx.Response(500, json={"error": "boom"}), "drei"])
    progress = []

    async def on_progress(value, total, message):
        progress.append((value, total))

    async with Client(server(fake)) as client:
        result = await client.call_tool(
            "batch",
            {"items": ["a", "b", "c"], "prompt": "Fasse zusammen", "system": "kurz"},
            progress_callback=on_progress,
        )
    assert not result.is_error, result.content
    assert result.structured_content["result"] == [
        {"index": 0, "output": "eins"},
        {"index": 1, "error": "boom"},
        {"index": 2, "output": "drei"},
    ]
    bodies = fake.chat_bodies()
    assert [b["messages"][-1]["content"] for b in bodies] == ["Fasse zusammen\n\na", "Fasse zusammen\n\nb",
                                                              "Fasse zusammen\n\nc"]
    assert all(b["messages"][0] == {"role": "system", "content": "kurz"} for b in bodies)
    assert progress[-1] == (3, 3)


async def test_batch_with_a_schema_returns_json_per_item():
    fake = FakeOllama(replies=['{"title": "A", "amount": 1}', '{"title": "B", "amount": 2}'])
    async with Client(server(fake)) as client:
        result = await client.call_tool("batch", {"items": ["a", "b"], "prompt": "Extrahiere", "schema": SCHEMA})
    assert result.structured_content["result"] == [
        {"index": 0, "output": {"title": "A", "amount": 1}},
        {"index": 1, "output": {"title": "B", "amount": 2}},
    ]
    assert all(b["format"] == SCHEMA for b in fake.chat_bodies())


async def test_batch_refuses_too_many_items():
    fake = FakeOllama()
    async with Client(server(fake, max_batch_items=2)) as client:
        result = await client.call_tool("batch", {"items": ["a", "b", "c"], "prompt": "x"})
    assert "at most 2" in error(result)
    assert fake.chat_bodies() == []


# --- status and waking deepthought


async def test_status_reports_version_and_loaded_models():
    fake = FakeOllama()
    async with Client(server(fake)) as client:
        result = await client.call_tool("status", {})
    assert result.structured_content == {
        "reachable": True,
        "version": "0.40.22",
        "model": "qwen4-35b-a3b",
        "model_loaded": True,
        "woke": False,
    }


async def test_status_does_not_wake_by_default():
    fake = FakeOllama(down=100)
    wol = FakeWol()
    async with Client(server(fake, wol=wol, wol_mac="18:c0:4d:00:00:01")) as client:
        result = await client.call_tool("status", {})
    assert result.structured_content["reachable"] is False
    assert wol.calls == []


async def test_a_sleeping_host_is_woken_before_the_request():
    fake = FakeOllama(down=3, replies=["wach"])
    wol = FakeWol()
    async with Client(server(fake, wol=wol, wol_mac="18:c0:4d:00:00:01", wol_broadcast="192.168.1.255")) as client:
        result = await client.call_tool("generate", {"prompt": "x"})
    assert text(result) == "wach"
    assert wol.calls[0] == ("18:c0:4d:00:00:01", "192.168.1.255", 9)


async def test_status_can_wake():
    fake = FakeOllama(down=2)
    wol = FakeWol()
    async with Client(server(fake, wol=wol, wol_mac="18:c0:4d:00:00:01")) as client:
        result = await client.call_tool("status", {"wake": True})
    assert result.structured_content["reachable"] is True
    assert result.structured_content["woke"] is True


async def test_an_unreachable_host_without_wake_on_lan_fails_fast():
    fake = FakeOllama(down=100)
    async with Client(server(fake)) as client:
        result = await client.call_tool("generate", {"prompt": "x"})
    assert "not reachable" in error(result)
    assert fake.chat_bodies() == []


async def test_waking_gives_up_after_the_timeout():
    fake = FakeOllama(down=10_000)
    async with Client(server(fake, wol_mac="18:c0:4d:00:00:01", wake_timeout=0.05)) as client:
        result = await client.call_tool("generate", {"prompt": "x"})
    assert "did not come up" in error(result)
    assert fake.chat_bodies() == []


@pytest.mark.parametrize("status", [401, 403])
async def test_a_refused_request_is_not_mistaken_for_a_sleeping_host(status):
    fake = FakeOllama(version_status=status)
    wol = FakeWol()
    async with Client(server(fake, wol=wol, wol_mac="18:c0:4d:00:00:01")) as client:
        result = await client.call_tool("generate", {"prompt": "x"})
    assert f"HTTP {status}" in error(result)
    assert wol.calls == []


# --- Wake-on-LAN


def test_the_magic_packet_is_six_ff_and_sixteen_times_the_mac():
    packet = magic_packet("18:c0:4d:d8:a9:5b")
    assert packet == b"\xff" * 6 + bytes.fromhex("18c04dd8a95b") * 16
    assert magic_packet("18-C0-4D-D8-A9-5B") == packet


def test_a_malformed_mac_is_refused():
    with pytest.raises(ValueError):
        magic_packet("18:c0:4d")


def test_the_magic_packet_is_sent_over_udp():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as receiver:
        receiver.bind(("127.0.0.1", 0))
        receiver.settimeout(2)
        send_magic_packet("18:c0:4d:d8:a9:5b", "127.0.0.1", receiver.getsockname()[1])
        data, _ = receiver.recvfrom(1024)
    assert data == magic_packet("18:c0:4d:d8:a9:5b")


# --- configuration


def test_config_from_the_environment(tmp_path):
    env = {
        "LOCAL_LLM_URL": "https://ollama.example/",
        "LOCAL_LLM_TOKEN": "t",
        "LOCAL_LLM_MODEL": "other",
        "LOCAL_LLM_CA_FILE": "/etc/ssl/certs/ca-certificates.crt",
        "LOCAL_LLM_ALLOWED_DIRS": f"{tmp_path}/a:{tmp_path}/b",
        "LOCAL_LLM_WOL_MAC": "18:c0:4d:d8:a9:5b",
        "LOCAL_LLM_WOL_BROADCAST": "192.168.1.255",
        "LOCAL_LLM_WAKE_TIMEOUT": "90",
        "LOCAL_LLM_RETRIES": "5",
        "LOCAL_LLM_RETRY_DELAY": "2.5",
    }
    config = Config.from_env(env)
    assert config.url == "https://ollama.example"
    assert config.token == "t"
    assert config.model == "other"
    assert config.ca_file == "/etc/ssl/certs/ca-certificates.crt"
    assert config.allowed_dirs == (Path(f"{tmp_path}/a"), Path(f"{tmp_path}/b"))
    assert config.wol_mac == "18:c0:4d:d8:a9:5b"
    assert config.wol_broadcast == "192.168.1.255"
    assert config.wake_timeout == 90
    assert config.retries == 5
    assert config.retry_delay == 2.5


def test_config_defaults_to_the_local_ollama():
    config = Config.from_env({})
    assert config.url == "http://127.0.0.1:11434"
    assert config.token is None
    assert config.model == "qwen4-35b-a3b"
    assert config.allowed_dirs == ()
    assert config.wol_mac is None
    assert config.retries == 2
    assert config.retry_delay == 1.0


def test_the_default_model_is_the_one_the_role_creates():
    defaults = (Path(__file__).resolve().parents[1] / "ansible/roles/ollama/defaults/main.yaml").read_text()
    assert f"- name: {Config().model}\n" in defaults


@pytest.mark.skipif(shutil.which("pdftoppm") is None, reason="needs poppler's pdftoppm")
def test_render_pdf_returns_one_png_per_page(tmp_path):
    pdf = tmp_path / "two.pdf"
    pdf.write_bytes(two_page_pdf())
    pages = render_pdf(pdf, 1, 5, 30)
    assert len(pages) == 2
    assert all(page.startswith(b"\x89PNG") for page in pages)


def two_page_pdf() -> bytes:
    """A minimal PDF with two empty pages, with a correct cross-reference table."""
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R 4 0 R] /Count 2 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 200 200] >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 200 200] >>",
    ]
    out = b"%PDF-1.4\n"
    offsets = []
    for number, body in enumerate(objects, start=1):
        offsets.append(len(out))
        out += b"%d 0 obj\n%s\nendobj\n" % (number, body)
    xref = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1)
    out += b"".join(b"%010d 00000 n \n" % o for o in offsets)
    out += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objects) + 1, xref)
    return out
