#!/usr/bin/env python3
"""Make a blind judging sheet from answers/*.jsonl: for every prompt, the answers of all runtimes/models are shuffled
under random ids. Writes blind/sheet.md (for the judge: prompt, reference, answers A..N with ids, a score line each),
blind/sheet.json, and blind/mapping.json (id -> label; keep it away from the judge). Seed via --seed for reproducibility."""
import argparse, glob, json, os, random, secrets
Q = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser(); ap.add_argument("--seed", type=int, default=None); ap.add_argument("--include-ha", action="store_true",
    help="also put HA tool prompts on the sheet (they are scored by check_tools.py anyway)")
a = ap.parse_args(); rnd = random.Random(a.seed if a.seed is not None else secrets.randbits(64))
prompts = {p["id"]: p for p in json.load(open(os.path.join(Q, "prompts.json")))["prompts"]}
answers = {}
for f in sorted(glob.glob(os.path.join(Q, "answers", "*.jsonl"))):
    for line in open(f):
        r = json.loads(line); answers.setdefault(r["id"], []).append(r)
os.makedirs(os.path.join(Q, "blind"), exist_ok=True)
mapping, sheet, md = {}, [], ["# Blind judging sheet", "",
    "Score each answer 1–5 (5 = correct, complete, natural German, fits the task; 1 = wrong or unusable).",
    "Note factual errors. Don't try to guess the model.", ""]
for pid, p in prompts.items():
    if p["category"] == "ha_tool" and not a.include_ha: continue
    items = answers.get(pid, []); rnd.shuffle(items); entry = {"prompt_id": pid, "answers": []}
    md += [f"## {pid} ({p['category']})", "", "**Prompt:**", "", "> " + p["user"].replace("\n", "\n> "), "",
           f"**Reference (for the judge):** {p.get('reference', '')}", ""]
    for r in items:
        aid = secrets.token_hex(3); mapping[aid] = {"label": r["label"], "prompt_id": pid}
        text = r.get("content", "") if "error" not in r else f"[error: {r['error']}]"
        if r.get("tool_calls"): text += "\n[tool calls: " + json.dumps(r["tool_calls"], ensure_ascii=False) + "]"
        entry["answers"].append({"id": aid, "text": text})
        md += [f"### Answer `{aid}`", "", text, "", "Score: __ / 5   Notes: ", ""]
    sheet.append(entry)
json.dump(sheet, open(os.path.join(Q, "blind", "sheet.json"), "w"), ensure_ascii=False, indent=1)
open(os.path.join(Q, "blind", "sheet.md"), "w").write("\n".join(md))
json.dump(mapping, open(os.path.join(Q, "blind", "mapping.json"), "w"), indent=1)
print(f"{len(sheet)} prompts, {len(mapping)} answers -> blind/sheet.md (mapping in blind/mapping.json)")
