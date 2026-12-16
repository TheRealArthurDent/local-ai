#!/usr/bin/env python3
"""Paperless-style classification over the OpenAI API: for every text in classify/docs.json (and, if present, the
model's own transcriptions of the private pages in ocr/<label>/private*.txt (optional real pages, never committed)), ask for title, correspondent, document type
and tags chosen from classify/taxonomy.json, as JSON. Writes classify/answers/<label>.jsonl."""
import argparse, glob, json, os, re, time, urllib.request, urllib.error
H = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser(); ap.add_argument("--base", required=True); ap.add_argument("--model", required=True); ap.add_argument("--label", required=True)
ap.add_argument("--api-key", default=os.environ.get("BENCH_API_KEY", "none")); a = ap.parse_args()
tax = json.load(open(f"{H}/classify/taxonomy.json")); docs = json.load(open(f"{H}/classify/docs.json"))
SYS = ("Du ordnest Dokumente für ein privates Dokumentenarchiv (Paperless-ngx) ein. Antworte ausschließlich mit einem JSON-Objekt "
       'der Form {"title": "...", "correspondent": "...", "document_type": "...", "tags": ["..."]}. '
       "title: kurzer deutscher Titel (max. 6 Wörter, ohne Datum). correspondent, document_type und tags nur aus diesen Listen wählen; "
       "passt kein Korrespondent, dann null. tags: 1 bis 4 passende Einträge.\n"
       f"Korrespondenten: {json.dumps(tax['correspondents'], ensure_ascii=False)}\n"
       f"Dokumenttypen: {json.dumps(tax['document_types'], ensure_ascii=False)}\n"
       f"Tags: {json.dumps(tax['tags'], ensure_ascii=False)}")
items = [(d["id"], d["text"]) for d in docs]
items += [(os.path.basename(f)[:-4], open(f).read()) for f in sorted(glob.glob(f"{H}/ocr/{a.label}/private*.txt"))]
os.makedirs(f"{H}/classify/answers", exist_ok=True); out = open(f"{H}/classify/answers/{a.label}.jsonl", "w")
for did, text in items:
    body = {"model": a.model, "temperature": 0, "max_tokens": 200, "chat_template_kwargs": {"enable_thinking": False}, "think": False,
            "messages": [{"role": "system", "content": SYS}, {"role": "user", "content": "Dokumenttext:\n" + text[:6000]}]}
    req = urllib.request.Request(a.base.rstrip("/") + "/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "Authorization": f"Bearer {a.api_key}"})
    t0 = time.perf_counter(); rec = {"id": did, "label": a.label}
    try:
        with urllib.request.urlopen(req, timeout=600) as r: raw = json.load(r)["choices"][0]["message"].get("content") or ""
        rec["raw"] = raw; m = re.search(r"\{.*\}", raw, re.S)
        rec["parsed"] = json.loads(m.group(0)) if m else None
    except urllib.error.HTTPError as e: rec["error"] = f"HTTP {e.code}"
    except Exception as e: rec["error"] = repr(e)[:200]
    rec["seconds"] = round(time.perf_counter() - t0, 2); out.write(json.dumps(rec, ensure_ascii=False) + "\n"); out.flush()
    p = rec.get("parsed") or {}; print(f"{did:10s} {rec['seconds']:5.1f}s {p.get('correspondent')} | {p.get('document_type')} | {p.get('tags')} | {p.get('title')} {rec.get('error', '')}", flush=True)
