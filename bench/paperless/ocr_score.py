#!/usr/bin/env python3
"""Character and word error rate of every transcription in ocr/<label>/ against the ground truth in docs/<id>.txt
(whitespace collapsed per line, empty lines dropped, code fences and markdown emphasis removed). Prints a markdown table
(mean CER/WER per label and variant) and writes ocr_scores.json. Private pages (private*, optional, never committed) are scored against the PDFs' own
text layer when it exists (itself OCR, so only indicative) and reported separately."""
import glob, json, os, re, statistics
from rapidfuzz.distance import Levenshtein
H = os.path.dirname(os.path.abspath(__file__))
def norm(t):
    t = re.sub(r"```[a-zA-Z]*", "", t).replace("**", "").replace("__", "")
    return "\n".join(" ".join(l.split()) for l in t.splitlines() if l.strip())
def cer(ref, hyp): return Levenshtein.distance(ref, hyp) / max(1, len(ref))
def wer(ref, hyp): r, h = ref.split(), hyp.split(); return Levenshtein.distance(r, h) / max(1, len(r))
refs = {os.path.basename(f)[:-4]: norm(open(f).read()) for f in glob.glob(os.path.join(H, "docs", "syn*.txt"))}
priv = {os.path.basename(f).split(".")[0]: norm(open(f).read()) for f in glob.glob(os.path.join(H, "private", "*.textlayer.txt"))}
res = {}
for d in sorted(glob.glob(os.path.join(H, "ocr", "*"))):
    label = os.path.basename(d)
    for f in glob.glob(os.path.join(d, "*.txt")):
        stem = os.path.basename(f)[:-4]; hyp = norm(open(f).read())
        if stem.startswith("syn"):
            doc, var = stem.split("_"); ref = refs[doc]
        elif stem.split("_")[0] in priv:
            doc, var = stem.split("_")[0], "private"; ref = priv[doc]
        else: continue
        res.setdefault(label, {}).setdefault(var, []).append({"doc": doc, "cer": cer(ref, hyp), "wer": wer(ref, hyp)})
json.dump(res, open(os.path.join(H, "ocr_scores.json"), "w"), indent=1)
vars_ = ["clean", "scan", "photo"]
print("| label | CER median clean / scan / photo | CER mean clean / scan / photo | WER median clean / scan / photo | failures (CER > 0.3) | private CER vs text layer |")
print("|---|---|---|---|---|---|")
def fmt(r, k, f): return " / ".join(f"{f([x[k] for x in r[v]]):.3f}" if v in r else "–" for v in vars_)
for label, r in sorted(res.items(), key=lambda kv: statistics.mean(x["cer"] for v in vars_ for x in kv[1].get(v, []))):
    fails = sum(1 for v in vars_ for x in r.get(v, []) if x["cer"] > 0.3)
    p = ", ".join(f"{x['doc']}:{x['cer']:.2f}" for x in sorted(r.get("private", []), key=lambda x: x["doc"])) or "–"
    print(f"| {label} | {fmt(r, 'cer', statistics.median)} | {fmt(r, 'cer', statistics.mean)} | {fmt(r, 'wer', statistics.median)} | {fails}/57 | {p} |")
print("\n19 synthetic documents per variant. CER = edit distance / reference length after whitespace normalisation (lower is better).")
