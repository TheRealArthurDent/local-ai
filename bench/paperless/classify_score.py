#!/usr/bin/env python3
"""Score classify/answers/*.jsonl against classify/docs.json: correspondent and document type exact match, tags
micro-F1, title match (token_set_ratio >= 70 against the expected title), JSON parse rate. Private pages are not scored."""
import glob, json, os
from rapidfuzz import fuzz
H = os.path.dirname(os.path.abspath(__file__)); gold = {d["id"]: d for d in json.load(open(f"{H}/classify/docs.json"))}
print("| label | JSON ok | correspondent | type | tags F1 | title | mean s |\n|---|---|---|---|---|---|---|")
rows = []
for f in sorted(glob.glob(f"{H}/classify/answers/*.jsonl")):
    recs = [json.loads(l) for l in open(f)]; recs = [r for r in recs if r["id"] in gold]
    n = len(recs); ok = c = t = ti = tp = fp = fn = 0; secs = 0
    for r in recs:
        g = gold[r["id"]]; p = r.get("parsed") or {}; secs += r.get("seconds", 0)
        if not isinstance(p, dict) or not p: continue
        ok += 1; c += p.get("correspondent") == g["correspondent"]; t += p.get("document_type") == g["document_type"]
        ti += fuzz.token_set_ratio(str(p.get("title", "")).lower(), g["title"].lower()) >= 70
        pt = set(p.get("tags") or []) if isinstance(p.get("tags"), list) else set(); gt = set(g["tags"])
        tp += len(pt & gt); fp += len(pt - gt); fn += len(gt - pt)
    f1 = 2 * tp / max(1, 2 * tp + fp + fn)
    rows.append((c / n, f"| {os.path.basename(f)[:-6]} | {ok}/{n} | {c/n:.0%} | {t/n:.0%} | {f1:.2f} | {ti/n:.0%} | {secs/n:.1f} |"))
for _, r in sorted(rows, reverse=True): print(r)
