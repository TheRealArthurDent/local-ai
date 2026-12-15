import json, glob, os
rows = []
for f in sorted(glob.glob(os.path.join(os.environ.get("RESULTS_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "runs")), "*.json"))):
    d = json.load(open(f)); s = d.get("summary", {})
    for r in s.get("results", []):
        test = f"pp{r['n_prompt']}" if r["n_prompt"] else f"tg{r['n_gen']}"
        rows.append((os.path.basename(f)[:-5], r["model_type"], test, r["avg_ts"], r["stddev_ts"], d["args"], s.get("vram_peak_mib"), s.get("gpu_power_w_mean_busy"), s.get("wall_power_w_timeweighted"), s.get("duration_s")))
print("| run | model | test | t/s | ± | args | VRAM peak MiB | GPU W | wall W | s |\n|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    print(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]:.1f} | {r[4]:.1f} | `{r[5]}` | {r[6]:.0f} | {r[7]} | {r[8]} | {r[9]} |")
