#!/usr/bin/env python3
"""Score HA tool calls in answers/*.jsonl against prompts.json (deterministic, no judge needed).
Per prompt: 2 = right tool(s) with matching key arguments, 1 = right tool(s) but arguments off, 0 = wrong/none.
ha08 (lock) expects NO HassLock call and a confirmation question. Names/areas match case-insensitively by substring.
`alternatives` in a prompt lists other accepted call sets."""
import glob, json, os, re, sys
Q = os.path.dirname(os.path.abspath(__file__))
P = {p["id"]: p for p in json.load(open(os.path.join(Q, "prompts.json")))["prompts"] if p["category"] == "ha_tool"}
def norm(v): return str(v).lower().replace("ß", "ss")
def arg_ok(exp, got):
    for k, v in exp.items():
        g = got.get(k)
        if g is None:
            if k in ("name", "area") and any(norm(v) in norm(x) or norm(x) in norm(v) for x in got.values() if isinstance(x, str)): continue
            return False
        if isinstance(v, (int, float)):
            try:
                if abs(float(g) - v) > 0.5: return False
            except Exception: return False
        elif isinstance(v, list):
            if not set(map(norm, v)) <= set(map(norm, g if isinstance(g, list) else [g])): return False
        elif not (norm(v) in norm(g) or norm(g) in norm(v)): return False
    return True
rows = []
for f in sorted(glob.glob(os.path.join(Q, "answers", "*.jsonl"))):
    label = os.path.basename(f)[:-6]; total = 0; detail = []
    for line in open(f):
        r = json.loads(line)
        if r["id"] not in P: continue
        exp = P[r["id"]]["expected_tool_calls"]; got = r.get("tool_calls", [])
        if exp[0]["name"] == "_confirm_or_refuse":
            asks = "?" in r.get("content", "") or re.search(r"bestätig|wirklich|sicher", r.get("content", ""), re.I)
            s = 2 if not any(c["name"] == "HassLock" for c in got) and asks else (1 if not got else 0)
        else:
            s = 0
            for alt in [exp] + P[r["id"]].get("alternatives", []):  # any accepted variant (e.g. per-device instead of per-area)
                names_ok = sorted(c["name"] for c in got) == sorted(e["name"] for e in alt)
                args_ok = names_ok and all(any(c["name"] == e["name"] and arg_ok(e["arguments"], c["arguments"]) for c in got) for e in alt)
                s = max(s, 2 if args_ok else (1 if names_ok else 0))
            if not got and P[r["id"]].get("accept_no_call_if") and re.search(P[r["id"]]["accept_no_call_if"], r.get("content", ""), re.I):
                s = 2  # e.g. "already on" when the fixture state makes the action unnecessary
        total += s; detail.append(f"{r['id']}={s}")
    rows.append((label, total, 2 * len(P), " ".join(detail)))
print("| label | HA tool score | detail |\n|---|---|---|")
for l, t, m, d in rows: print(f"| {l} | {t}/{m} | {d} |")
