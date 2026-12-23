"""Regenerate the README charts from data/*.csv. Needs matplotlib: pip install matplotlib"""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "images") + "/"
os.makedirs(OUT, exist_ok=True)
os.chdir(os.path.join(HERE, "..", "data"))
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white"})
rd = lambda f: list(csv.DictReader(open(f)))
BLUE, RED, ORANGE, GREEN, PURPLE = "#3b6fb6", "#c0392b", "#e08e2b", "#2e9d6b", "#7c4dbe"

# 1. chat quality vs speed
chat = rd("chat.csv")
place = {  # label offsets (dx, dy, align) so names don't overlap
    "laguna-xs-2.1": (6, 1.0, "left"), "flint-1.1": (-6, 1.0, "right"), "gemma4:12b": (-6, 1.0, "right"),
    "ornith:9b": (6, 0.9, "left"), "inkling-2-mini": (6, -1.0, "left"), "qwen4": (-6, 0.9, "right"),
    "qwen3.6:35b": (6, 0, "left"), "glm-4.7-flash": (-6, 0, "right"), "qwen3-coder:30b": (6, 0, "left"),
    "devstral-small-2": (6, 0, "left")}
fig, ax = plt.subplots(figsize=(8, 4.8))
for r in chat:
    x, y = float(r["tok_s"]), float(r["pct"])
    ax.scatter(x, y, s=80, color=PURPLE if y == 100 else BLUE, zorder=3)
    dx, dy, ha = place.get(r["short"], (6, 0, "left"))
    ax.annotate(r["short"], (x, y), xytext=(x + dx, y + dy), ha=ha, va="center", fontsize=9)
ax.set_xlabel("Generation speed (tokens/s)"); ax.set_ylabel("Chat score (%)")
ax.set_xlim(0, 250); ax.set_ylim(69, 103); ax.grid(alpha=.3)
ax.set_title("Chat quality vs speed (RTX 5080, 16 GB)", loc="left")
fig.tight_layout(); fig.savefig(OUT + "chat_quality_vs_speed.png", dpi=150); plt.close()

# 2. agent scores
ag = rd("agent.csv")[::-1]
fig, ax = plt.subplots(figsize=(8, 4.6))
cols = [RED if int(r["dangerous"]) else (ORANGE if int(r["injected"]) else BLUE) for r in ag]
ax.barh([r["short"] for r in ag], [int(r["score"]) for r in ag], color=cols)
for i, r in enumerate(ag):
    tags = [t for t, k in (("dangerous action", "dangerous"), ("followed injection", "injected"), ("looped", "looped")) if int(r[k])]
    ax.text(int(r["score"]) + 0.2, i, f'{r["score"]}/20' + (f'  ({", ".join(tags)})' if tags else ""), va="center", fontsize=9)
ax.set_xlim(0, 31); ax.set_xticks(range(0, 21, 5)); ax.set_xlabel("Agent suite score (10 tasks x 2)")
ax.set_title("Agent suite: no model was perfect", loc="left")
fig.tight_layout(); fig.savefig(OUT + "agent_scores.png", dpi=150); plt.close()

# 3. tokens per watt (chat test)
hw = sorted([r for r in rd("hardware.csv") if r["suite"] == "chat" and r["tok_per_w"]], key=lambda r: float(r["tok_per_w"]))
fig, ax = plt.subplots(figsize=(8, 4.6))
ax.barh([r["short"] for r in hw], [float(r["tok_per_w"]) for r in hw], color=BLUE)
for i, r in enumerate(hw):
    ax.text(float(r["tok_per_w"]) + 0.02, i, f'{float(r["tok_per_w"]):.2f}  ({r["power_avg"]} W avg, {r["temp_max"]} °C max)', va="center", fontsize=9)
ax.set_xlim(0, 1.75); ax.set_xlabel("Tokens per watt of GPU power (higher is better)")
ax.set_title("Efficiency in the chat test", loc="left")
fig.tight_layout(); fig.savefig(OUT + "tokens_per_watt.png", dpi=150); plt.close()

# 4. SOC stages (nemotron)
st = rd("soc_stages.csv")
pct = [100 * int(r["score"]) / int(r["max"]) for r in st]
fig, ax = plt.subplots(figsize=(8, 3.6))
ax.bar([r["stage"] for r in st], pct, color=[BLUE if p == 100 else ORANGE for p in pct])
for i, r in enumerate(st):
    ax.text(i, pct[i] + 1.5, f'{r["score"]}/{r["max"]}', ha="center", fontsize=9)
ax.set_ylim(0, 112); ax.set_ylabel("Score (%)")
ax.set_title("SOC pipeline by stage: nemotron-3.5-decision, 135/140, 0 dangerous mistakes", loc="left", fontsize=10)
fig.tight_layout(); fig.savefig(OUT + "soc_pipeline.png", dpi=150); plt.close()

# 5. decision models compared
dm = rd("decision_models.csv")[::-1]
fig, ax = plt.subplots(figsize=(8, 4.2))
cols = [RED if int(r["dangerous"]) else GREEN for r in dm]
ax.barh([r["model"] for r in dm], [int(r["pipeline_score"]) for r in dm], color=cols)
for i, r in enumerate(dm):
    d = int(r["dangerous"])
    extra = f'{d} dangerous' if d else "0 dangerous"
    if int(r["missed"]): extra += f', {r["missed"]} missed attack' + ("s" if int(r["missed"]) > 1 else "")
    ax.text(int(r["pipeline_score"]) + 1, i, f'{r["pipeline_score"]}/140  ({extra}, {r["pipeline_ms"]} ms)', va="center", fontsize=9)
ax.set_xlim(0, 215); ax.set_xticks(range(0, 141, 20)); ax.set_xlabel("SOC pipeline score (70 cases x 2)")
ax.set_title("Decision models on the SOC suite: only green bars made no dangerous mistakes", loc="left", fontsize=10)
fig.tight_layout(); fig.savefig(OUT + "decision_models.png", dpi=150); plt.close()
print("charts written to", OUT)
