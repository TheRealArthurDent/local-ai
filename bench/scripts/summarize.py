import json, re, sys, statistics
base, start, end, rc = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
try:
    d = json.load(open(base + ".json"))
except Exception:
    d = {}
out = d.get("output", "")
i = out.find("["); j = out.rfind("]")
res = json.loads(out[i:j+1]) if i >= 0 and j > i else []
gpu = [l.split(", ") for l in open(base + ".gpu.csv") if l.count(",") == 3]
mem = [float(g[1]) for g in gpu]; pw = [float(g[2]) for g in gpu if g[2] not in ("[N/A]",)]
pts = []
for l in open(base + ".power.log"):
    m = re.search(r"^\s*([\d.]+)s .*apower=([\d.]+).*aenergy=([\d.]+)", l)
    if m:
        p = (float(m.group(1)), float(m.group(2)), float(m.group(3)))
        if not pts or pts[-1][:2] != p[:2]: pts.append(p)
walls = [p[1] for p in pts]
# time-weighted mean of the reported power (the plug reports on change), from the first to the last report
tw = None
if len(pts) > 1:
    tw = sum(pts[k][1] * (pts[k+1][0] - pts[k][0]) for k in range(len(pts) - 1)) / (pts[-1][0] - pts[0][0])
en = [(t, e) for t, _, e in pts]
summary = {
    "rc": rc, "duration_s": end - start,
    "results": [{k: r.get(k) for k in ("n_prompt", "n_gen", "avg_ts", "stddev_ts", "n_gpu_layers", "n_cpu_moe", "tensor_buft_overrides", "build_number", "build_commit", "gpu_info", "model_type", "model_size")} for r in res],
    "vram_peak_mib": max(mem) if mem else None,
    "gpu_power_w_mean_busy": round(statistics.mean([p for p in pw if p > 40]), 1) if any(p > 40 for p in pw) else None,
    "wall_power_w_samples": len(walls),
    "wall_power_w_timeweighted": round(tw, 1) if tw else None,
    "wall_power_w_max": max(walls) if walls else None,
    "wall_power_w_from_energy": round((en[-1][1]-en[1][1])*3600/(en[-1][0]-en[1][0]), 1) if len(en) > 2 else None,
    "wall_power_w_mean": round(statistics.mean(walls), 1) if walls else None,
}
d["summary"] = summary
json.dump(d, open(base + ".json", "w"), indent=2)
print(json.dumps(summary, indent=1))
