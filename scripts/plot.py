"""Draw assets/hit-at-1.png from results/comparison.json: python scripts/plot.py"""
import json, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
r = json.load(open("results/comparison.json"))
sets = list(r.keys()); methods = ["vector", "bm25", "hybrid"]
colors = {"vector": "#257de0", "bm25": "#f47230", "hybrid": "#00b894"}
fig, ax = plt.subplots(figsize=(8, 4.6), dpi=120)
w = 0.26
for i, m in enumerate(methods):
    xs = [j + (i - 1) * (w + 0.02) for j in range(len(sets))]
    vals = [r[s][m]["hit@1"] * 100 for s in sets]
    bars = ax.bar(xs, vals, w, color=colors[m], label=m)
    for x, v in zip(xs, vals):
        ax.text(x, v + 1.5, f"{v:.0f}%", ha="center", fontsize=10, color="#191919")
ax.set_xticks(range(len(sets)), [f"{s}\n(n={26 if 'Para' in s else 12})" for s in sets], color="#191919")
ax.set_ylabel("hit@1 (%)", color="#666666"); ax.set_ylim(0, 110)
ax.set_title("Top-1 retrieval accuracy (hit@1) by method and query type", color="#191919", loc="left")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.spines["left"].set_color("#cccccc"); ax.spines["bottom"].set_color("#cccccc")
ax.yaxis.grid(True, color="#eeeeee"); ax.set_axisbelow(True); ax.tick_params(colors="#666666")
ax.legend(frameon=False, ncol=3, loc="upper right")
fig.text(0.01, 0.01, "Synthetic Quillstack docs, 18 chunks. Small query sets: treat as directional.", fontsize=8, color="#666666")
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig("assets/hit-at-1.png")
