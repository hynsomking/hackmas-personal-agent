# hackmas-personal-agent

Personal AI-news & opportunity scout agent running on a Fly.io Sprite (Hack-mas 2026).

- Sprite: `hackmas-agent` (Fly.io Sprites, $1 welcome credit, no card)
- Sprites connector: GitHub (OAuth, prefix `hackmas-*`)
- Model: OpenRouter free model `openrouter/free` when `OPENROUTER_API_KEY` is set; otherwise extractive digest

## Run

```bash
git clone https://github.com/hynsomking/hackmas-personal-agent.git
cd hackmas-personal-agent
python3 agent.py   # writes report.md
```

The agent fetches today's AI-agent signals from Hacker News, summarizes them, and writes a daily brief with an opportunity radar to `report.md`.
