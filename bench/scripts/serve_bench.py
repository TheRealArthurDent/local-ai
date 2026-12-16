#!/usr/bin/env python3
"""Server-side benchmark over an OpenAI-compatible chat API (llama-server, ik_llama server, Ollama, vLLM, Strata).

Per scenario and mode, 5 requests (one per user message), streaming, temperature 0:
  TTFT      = time from sending until the first streamed token (content or reasoning)
  gen t/s   = (completion_tokens - 1) / (t_last - t_first)
  prompt t/s= prompt_tokens / TTFT (approximate; includes request overhead)
Modes: cold = a random nonce at the start of the system prompt defeats prefix caching;
       warm = identical system prompt each time (realistic for HA Assist; the server may reuse its prompt cache).
Thinking is turned off where the server understands it (chat_template_kwargs, think, reasoning_effort).
Stdlib only. Usage: serve_bench.py --base http://127.0.0.1:8080/v1 --model NAME --label RUN [--api-key KEY] [--out DIR]
"""
import argparse, json, os, statistics, time, uuid, urllib.request

ap = argparse.ArgumentParser()
ap.add_argument("--base", required=True); ap.add_argument("--model", required=True); ap.add_argument("--label", required=True)
ap.add_argument("--api-key", default=os.environ.get("BENCH_API_KEY", "none"))
ap.add_argument("--fixtures", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fixtures"))
ap.add_argument("--out", default=os.environ.get("RESULTS_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "runs")))
ap.add_argument("--scenarios", default="ha_voice,short_question"); ap.add_argument("--modes", default="cold,warm")
ap.add_argument("--no-think-off", action="store_true", help="don't send the thinking-off fields")
a = ap.parse_args()
req = json.load(open(os.path.join(a.fixtures, "requests_de.json")))

def one(system, user, max_tokens):
    body = {"model": a.model, "stream": True, "temperature": 0, "seed": 1, "max_tokens": max_tokens,
            "stream_options": {"include_usage": True},
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    if not a.no_think_off:
        body.update({"chat_template_kwargs": {"enable_thinking": False}, "think": False})
    body.update(json.loads(os.environ.get("EXTRA_BODY", "{}")))  # e.g. {"reasoning_effort": "none"} for Ollama /v1
    r = urllib.request.Request(a.base.rstrip("/") + "/chat/completions", data=json.dumps(body).encode(),
                               headers={"Content-Type": "application/json", "Authorization": f"Bearer {a.api_key}"})
    t0 = time.perf_counter(); t_first = t_last = None; text = ""; usage = None; timings = None; n_chunks = 0
    with urllib.request.urlopen(r, timeout=600) as resp:
        for raw in resp:
            line = raw.decode("utf-8", "replace").strip()
            if not line.startswith("data:"): continue
            data = line[5:].strip()
            if data == "[DONE]": break
            ev = json.loads(data)
            usage = ev.get("usage") or usage; timings = ev.get("timings") or timings
            for ch in ev.get("choices", []):
                d = ch.get("delta", {}); piece = (d.get("content") or "") + (d.get("reasoning_content") or d.get("reasoning") or "")
                if piece:
                    now = time.perf_counter(); n_chunks += 1
                    if t_first is None: t_first = now
                    t_last = now; text += piece
    t_end = time.perf_counter()
    ct = (usage or {}).get("completion_tokens") or n_chunks; pt = (usage or {}).get("prompt_tokens")
    ttft = (t_first - t0) if t_first else None
    gen = (ct - 1) / (t_last - t_first) if t_first and t_last and t_last > t_first and ct > 1 else None
    return {"ttft_s": ttft, "gen_tps": gen, "prompt_tokens": pt, "completion_tokens": ct, "total_s": t_end - t0,
            "prompt_tps": (pt / ttft) if pt and ttft else None, "server_timings": timings, "text": text}

def epp():
    try: return open("/sys/devices/system/cpu/cpu0/cpufreq/energy_performance_preference").read().strip()
    except Exception: return None
result = {"epp": epp(), "label": a.label, "base": a.base, "model": a.model, "time": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "scenarios": {}}
one("Hallo", "Sag Hallo.", 8)  # warm-up: load weights, CUDA graphs
for sc in a.scenarios.split(","):
    cfg = req[sc]
    system = open(os.path.join(a.fixtures, cfg["system_file"])).read() if "system_file" in cfg else cfg["system"]
    for mode in a.modes.split(","):
        runs = []
        for u in cfg["users"]:
            s = (f"[Sitzung {uuid.uuid4().hex[:12]}]\n" + system) if mode == "cold" else system
            runs.append(one(s, u, cfg["max_tokens"]))
        med = lambda k: statistics.median([x[k] for x in runs if x[k] is not None]) if any(x[k] is not None for x in runs) else None
        result["scenarios"][f"{sc}/{mode}"] = {"median_ttft_s": med("ttft_s"), "median_gen_tps": med("gen_tps"),
            "median_prompt_tps": med("prompt_tps"), "median_prompt_tokens": med("prompt_tokens"),
            "median_completion_tokens": med("completion_tokens"), "runs": runs}
        m = result["scenarios"][f"{sc}/{mode}"]
        print(f"{a.label:28s} {sc+'/'+mode:22s} TTFT {m['median_ttft_s'] or 0:6.3f}s  gen {m['median_gen_tps'] or 0:6.1f} t/s  "
              f"prompt {m['median_prompt_tps'] or 0:7.0f} t/s  ptok {m['median_prompt_tokens']}  ctok {m['median_completion_tokens']}", flush=True)
os.makedirs(a.out, exist_ok=True)
fn = os.path.join(a.out, f"serve-{a.label}-{time.strftime('%Y%m%dT%H%M%S')}.json")
json.dump(result, open(fn, "w"), indent=2, ensure_ascii=False); print("wrote", fn)
