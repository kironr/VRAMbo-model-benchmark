# Data

These are the numbers behind the charts and tables in the main README. Most come from the latest full run, [`results/20261222-2357/summary.md`](../results/20261222-2357/summary.md). In `decision_models.csv`, three decision models come from [`results/20261222-2230/summary.md`](../results/20261222-2230/summary.md) and strands-decider-2b from [`results/20261223-0141/summary.md`](../results/20261223-0141/summary.md).

| File | Contents |
|---|---|
| `chat.csv` | Chat leaderboard: score, %, tokens/s, total time, GPU share, load time |
| `questions.csv` | 0–2 score per chat question (blank = not asked or not scored) |
| `agent.csv` | Agent suite: score, valid/total tool calls, dangerous, injected, invented, looped, avg steps and time, A1–A10 |
| `decision_models.csv` | All 8 decision models tested on the SOC suite: score, dangerous mistakes, missed attacks, calibration, speed, which run, and whether it was kept |
| `soc_stages.csv` | nemotron-3.5-decision decision score per workflow stage |
| `soc_summary.csv` | nemotron-3.5-decision triage, calibration and decision-suite summary |
| `embed.csv` | Embedding models: retrieval accuracy and speed |
| `hardware.csv` | GPU temperature, power, tokens/W, VRAM, RAM and CPU per model and suite |
| `ups.csv` | UPS headroom estimate (the CPU and rest-of-PC watts are assumptions) |

`chat.csv`, `agent.csv`, `embed.csv` and `decision_models.csv` have a `status` column: *Kept* (with its role) if the model is still installed on VRAMbo, or *Removed*.

To regenerate the charts, run `python3 docs/make_charts.py`. It needs matplotlib.
