import json, glob, os
rows = {}
for f in sorted(glob.glob(os.path.join(os.environ.get("RESULTS_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "runs")), "serve-*.json"))):
    d = json.load(open(f)); rows[d["label"]] = d
print("| run | HA cold TTFT s | HA warm TTFT s | HA gen t/s | short TTFT s | short gen t/s | HA prompt tok |\n|---|---|---|---|---|---|---|")
for k, d in rows.items():
    s = d["scenarios"]
    def g(sc, key, fmt):
        v = s.get(sc, {}).get(key)
        return format(v, fmt) if v is not None else "–"
    print(f"| {k} | {g('ha_voice/cold', 'median_ttft_s', '.2f')} | {g('ha_voice/warm', 'median_ttft_s', '.2f')} | {g('ha_voice/cold', 'median_gen_tps', '.1f')} | "
          f"{g('short_question/cold', 'median_ttft_s', '.2f')} | {g('short_question/cold', 'median_gen_tps', '.1f')} | {g('ha_voice/cold', 'median_prompt_tokens', '.0f')} |")
