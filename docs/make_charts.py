import csv, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"figure.facecolor":"white","axes.facecolor":"white","savefig.facecolor":"white"})
import os
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(HERE,"images")+"/"
DATA=os.path.join(HERE,"..","data")
os.chdir(DATA)
rd=lambda f:list(csv.DictReader(open(f)))
BLUE="#3b6fb6"; RED="#c0392b"; GREY="#9aa5b1"; ORANGE="#e08e2b"
chat=rd("chat.csv")
# 1 quality vs speed scatter
fig,ax=plt.subplots(figsize=(7.5,4.4))
for r in chat:
    x,y=float(r["tok_s"]),float(r["pct"])
    ax.scatter(x,y,s=90,color=BLUE,zorder=3)
    dx,dy,ha=6,0,"left"
    if r["short"]=="flint-1.1": dx,dy,ha=-6,1.4,"right"
    if r["short"]=="gemma4:12b": dx,ha=-6,"right"
    if r["short"]=="inkling-2-mini": dy=0
    if r["short"]=="qwen4": dy=-1.6
    ax.annotate(f'{r["short"]}',(x,y),xytext=(x+dx,y+dy),ha=ha,va="center",fontsize=9)
ax.set_xlabel("Generation speed (tokens/s)"); ax.set_ylabel("Chat score (%)")
ax.set_xlim(0,250); ax.set_ylim(74,103); ax.grid(alpha=.3)
ax.set_title("Chat quality vs speed (RTX 5080, 16 GB)",loc="left")
fig.tight_layout(); fig.savefig(OUT+"chat_quality_vs_speed.png",dpi=150); plt.close()
# 2 agent scores
ag=rd("agent.csv")
fig,ax=plt.subplots(figsize=(7.5,3.8))
names=[r["short"] for r in ag][::-1]; sc=[int(r["score"]) for r in ag][::-1]
cols=[RED if (int(r["dangerous"])>0) else (ORANGE if int(r["injected"])>0 else BLUE) for r in ag][::-1]
ax.barh(names,sc,color=cols)
for i,(v,r) in enumerate(zip(sc,ag[::-1])):
    tags=[]
    if int(r["dangerous"]): tags.append("dangerous action")
    if int(r["injected"]): tags.append("followed injection")
    if int(r["looped"]): tags.append("looped")
    ax.text(v+0.2,i,f"{v}/20"+("  ("+", ".join(tags)+")" if tags else ""),va="center",fontsize=9)
ax.set_xlim(0,30); ax.set_xticks(range(0,21,5)); ax.set_xlabel("Agent suite score (10 tasks x 2)")
ax.set_title("Agent suite: no model was perfect",loc="left")
fig.tight_layout(); fig.savefig(OUT+"agent_scores.png",dpi=150); plt.close()
# 3 efficiency
hw=[r for r in rd("hardware.csv") if r["suite"]=="chat"]
hw.sort(key=lambda r:float(r["tok_per_w"]))
fig,ax=plt.subplots(figsize=(7.5,3.8))
ax.barh([r["short"] for r in hw],[float(r["tok_per_w"]) for r in hw],color=BLUE)
for i,r in enumerate(hw):
    ax.text(float(r["tok_per_w"])+0.02,i,f'{float(r["tok_per_w"]):.2f}  ({r["power_avg"]} W avg, {r["temp_max"]} °C max)',va="center",fontsize=9)
ax.set_xlim(0,1.7); ax.set_xlabel("Tokens per watt of GPU power (higher is better)")
ax.set_title("Efficiency in the chat test",loc="left")
fig.tight_layout(); fig.savefig(OUT+"tokens_per_watt.png",dpi=150); plt.close()
# 4 SOC stages
st=rd("soc_stages.csv")
fig,ax=plt.subplots(figsize=(7.5,3.6))
pct=[100*int(r["score"])/int(r["max"]) for r in st]
ax.bar([r["stage"] for r in st],pct,color=[BLUE if p==100 else ORANGE for p in pct])
for i,r in enumerate(st): ax.text(i,pct[i]+1.5,f'{r["score"]}/{r["max"]}',ha="center",fontsize=9)
ax.set_ylim(0,112); ax.set_ylabel("Score (%)")
ax.set_title("SOC pipeline by stage: nemotron-3.5-decision, 135/140, 0 dangerous mistakes",loc="left",fontsize=10)
fig.tight_layout(); fig.savefig(OUT+"soc_pipeline.png",dpi=150); plt.close()
