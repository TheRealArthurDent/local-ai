#!/usr/bin/env python3
"""Send document images to a vision model over the OpenAI API and store the transcriptions.
Usage: ocr_collect.py --base URL --model NAME --label LABEL [--images DIR ...] [--api-key KEY]
Writes ocr/<label>/<image stem>.txt and ocr/<label>/_meta.jsonl (seconds, tokens, errors)."""
import argparse, base64, glob, json, os, time, urllib.request, urllib.error
H = os.path.dirname(os.path.abspath(__file__))
PROMPT = ("Transkribiere den gesamten Text dieses Dokuments vollständig und exakt, Zeile für Zeile, in der Reihenfolge "
          "des Dokuments. Gib nur den Text aus: keine Erklärungen, keine Zusammenfassung, kein Markdown, keine Codeblöcke. "
          "Tabellenzeilen als eine Zeile mit Leerzeichen zwischen den Spalten.")
ap = argparse.ArgumentParser(); ap.add_argument("--base", required=True); ap.add_argument("--model", required=True)
ap.add_argument("--label", required=True); ap.add_argument("--images", nargs="+", default=[os.path.join(H, "img")])
ap.add_argument("--api-key", default=os.environ.get("BENCH_API_KEY", "none")); ap.add_argument("--max-tokens", type=int, default=2048)
a = ap.parse_args(); out = os.path.join(H, "ocr", a.label); os.makedirs(out, exist_ok=True); meta = open(os.path.join(out, "_meta.jsonl"), "a")
files = sorted(f for d in a.images for f in glob.glob(os.path.join(d, "*")) if f.lower().endswith((".png", ".jpg", ".jpeg")))
for f in files:
    stem = os.path.splitext(os.path.basename(f))[0]
    mime = "image/png" if f.endswith(".png") else "image/jpeg"
    b64 = base64.b64encode(open(f, "rb").read()).decode()
    body = {"model": a.model, "temperature": 0, "max_tokens": a.max_tokens, "chat_template_kwargs": {"enable_thinking": False}, "think": False,
            "messages": [{"role": "user", "content": [{"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}},
                                                      {"type": "text", "text": PROMPT}]}]}
    req = urllib.request.Request(a.base.rstrip("/") + "/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "Authorization": f"Bearer {a.api_key}"})
    t0 = time.perf_counter(); rec = {"image": stem}
    try:
        with urllib.request.urlopen(req, timeout=900) as r: resp = json.load(r)
        text = resp["choices"][0]["message"].get("content") or ""
        open(os.path.join(out, stem + ".txt"), "w").write(text); rec.update(usage=resp.get("usage"), finish=resp["choices"][0].get("finish_reason"))
    except urllib.error.HTTPError as e: rec["error"] = f"HTTP {e.code}: {e.read()[:300].decode('utf-8', 'replace')}"
    except Exception as e: rec["error"] = repr(e)
    rec["seconds"] = round(time.perf_counter() - t0, 2); meta.write(json.dumps(rec) + "\n"); meta.flush()
    print(f"{stem:20s} {rec['seconds']:6.1f}s {rec.get('error', '')[:120]}", flush=True)
