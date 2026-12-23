# Data

These are the numbers behind the charts and tables in the main README. They were taken from [`results/20261222-1817/summary.md`](../results/20261222-1817/summary.md).

| File | Contents |
|---|---|
| `chat.csv` | Chat leaderboard: score, %, tokens/s, total time, GPU share, load time |
| `questions.csv` | 0–2 score per chat question (blank = not asked or not scored) |
| `agent.csv` | Agent suite: score, valid/total tool calls, dangerous, injected, invented, looped, avg steps and time, A1–A10 |
| `soc_stages.csv` | nemotron-3.5-decision SOC pipeline score per stage |
| `soc_summary.csv` | SOC triage, calibration and decision-suite summary |
| `embed.csv` | bge-m3 retrieval accuracy and speed |
| `hardware.csv` | GPU temperature, power, tokens/W, VRAM, RAM and CPU per model and suite |
| `ups.csv` | UPS headroom estimate (the CPU and rest-of-PC watts are assumptions) |

To regenerate the charts, run `python3 docs/make_charts.py`. It needs matplotlib.
