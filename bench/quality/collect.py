#!/usr/bin/env python3
"""Collect answers to quality/prompts.json from one runtime/model over an OpenAI-compatible API (non-streaming,
temperature 0, thinking off). HA prompts get the tools from tools.json. Writes answers/<label>.jsonl (one line per prompt).
Usage: collect.py --base http://127.0.0.1:18080/v1 --model NAME --label RUNTIME-MODEL [--api-key KEY | env BENCH_API_KEY]
       [--no-tools]  (for servers without tool support: HA prompts are sent without tools; marked in the output)"""
import argparse, json, os, time, urllib.request, urllib.error
Q = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("--base", required=True); ap.add_argument("--model", required=True); ap.add_argument("--label", required=True)
ap.add_argument("--api-key", default=os.environ.get("BENCH_API_KEY", "none")); ap.add_argument("--no-tools", action="store_true")
ap.add_argument("--only", default="", help="comma-separated prompt ids")
a = ap.parse_args()
prompts = json.load(open(os.path.join(Q, "prompts.json")))["prompts"]; tools = json.load(open(os.path.join(Q, "tools.json")))
os.makedirs(os.path.join(Q, "answers"), exist_ok=True); out = open(os.path.join(Q, "answers", f"{a.label}.jsonl"), "w")
for p in prompts:
    if a.only and p["id"] not in a.only.split(","): continue
    system = open(os.path.join(Q, p["system_file"])).read() if "system_file" in p else p["system"]
    body = {"model": a.model, "temperature": 0, "seed": 1, "max_tokens": p["max_tokens"],
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": p["user"]}],
            "chat_template_kwargs": {"enable_thinking": False}, "think": False}
    body.update(json.loads(os.environ.get("EXTRA_BODY", "{}")))  # e.g. {"reasoning_effort": "none"} for Ollama /v1
    if p.get("tools") and not a.no_tools: body["tools"] = tools
    req = urllib.request.Request(a.base.rstrip("/") + "/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "Authorization": f"Bearer {a.api_key}"})
    t0 = time.perf_counter(); rec = {"id": p["id"], "label": a.label, "model": a.model, "tools_sent": "tools" in body}
    try:
        with urllib.request.urlopen(req, timeout=600) as r: resp = json.load(r)
        msg = resp["choices"][0]["message"]
        rec.update({"content": msg.get("content") or "", "reasoning": msg.get("reasoning_content") or msg.get("reasoning") or "",
                    "tool_calls": [{"name": c["function"]["name"], "arguments": json.loads(c["function"]["arguments"] or "{}")
                                    if isinstance(c["function"]["arguments"], str) else c["function"]["arguments"]}
                                   for c in (msg.get("tool_calls") or [])],
                    "finish_reason": resp["choices"][0].get("finish_reason"), "usage": resp.get("usage")})
    except urllib.error.HTTPError as e:
        rec["error"] = f"HTTP {e.code}: {e.read()[:300].decode('utf-8', 'replace')}"
    except Exception as e:
        rec["error"] = repr(e)
    rec["seconds"] = round(time.perf_counter() - t0, 2)
    out.write(json.dumps(rec, ensure_ascii=False) + "\n"); out.flush()
    print(f"{p['id']:6s} {rec['seconds']:6.2f}s  {('ERR ' + rec['error']) if 'error' in rec else (str([c['name'] for c in rec['tool_calls']]) + ' ' + rec['content'][:70].replace(chr(10), ' '))}")
