# local-llm-mcp

An MCP server (stdio) through which Claude Code sessions in the home network hand work to the local LLM on
`deepthought`: Ollama with the model of `ansible/roles/ollama` (`qwen4-35b-a3b`). It is meant for data that should stay
in the house and for bulk work where a mid-size model is good enough; planning, code and reviews stay with Claude.

## Tools

| Tool | What it does |
| --- | --- |
| `generate` | One prompt (plus optional system prompt) in, text out. Thinking is off unless `think` is set. |
| `extract` | Text and a JSON Schema in, JSON out: Ollama's structured output, checked against the schema, one retry. |
| `vision` | An image (PNG, JPEG, WebP) or PDF pages (rendered by poppler's `pdftoppm`) in, text out: OCR, descriptions. |
| `batch` | The same prompt over many inputs, one after another, with progress; optionally JSON per item. |
| `status` | Reachable? Ollama's version, and whether the model is loaded. With `wake`, wakes the host first. |

Before each request the server checks that Ollama answers. If it doesn't and a MAC address is configured, it sends a
Wake-on-LAN magic packet and waits until Ollama is up. Running inference keeps the host busy, so its idle shutdown
doesn't strike while a request is in progress.

`vision` reads files only below the directories in `LOCAL_LLM_ALLOWED_DIRS`; without any, it reads none. The server
logs neither prompts nor answers.

## Configuration

Environment variables, usually set by a wrapper script that Claude Code starts:

| Variable | Default | Meaning |
| --- | --- | --- |
| `LOCAL_LLM_URL` | `http://127.0.0.1:11434` | Ollama's base URL |
| `LOCAL_LLM_TOKEN` | – | Bearer token, sent as `Authorization` header |
| `LOCAL_LLM_MODEL` | `qwen4-35b-a3b` | The model |
| `LOCAL_LLM_CA_FILE` | system CAs | CA bundle for https |
| `LOCAL_LLM_ALLOWED_DIRS` | – | Directories `vision` may read from, separated by `:` |
| `LOCAL_LLM_WOL_MAC` | – | MAC address to wake; without it, an unreachable host is an error |
| `LOCAL_LLM_WOL_BROADCAST` | `255.255.255.255` | Broadcast address for the magic packet |
| `LOCAL_LLM_WAKE_TIMEOUT` | `180` | Seconds to wait for Ollama after waking |
| `LOCAL_LLM_REQUEST_TIMEOUT` | `600` | Seconds one request may take |
| `LOCAL_LLM_RETRIES` | `2` | Extra attempts when Ollama answers 502/503/504 or the connection fails; other errors and timeouts are not retried |
| `LOCAL_LLM_RETRY_DELAY` | `1.0` | Seconds before the first retry, doubling for every further one |

## Use

```sh
python3 -m venv /opt/local-llm-mcp && /opt/local-llm-mcp/bin/pip install ./mcp-server
claude mcp add --scope user local-llm -- /opt/local-llm-mcp/bin/local-llm-mcp
```

Tests: `.venv/bin/pytest tests/test_local_llm_mcp.py` (Ollama is mocked).
