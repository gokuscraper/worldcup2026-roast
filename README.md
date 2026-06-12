<p align="center">
  <img src="logo.svg" width="60" alt="World Cup 2026 Roast logo">
</p>

<h1 align="center">World Cup 2026 Roast</h1>

<p align="center">
  <em>AI-powered savage football match analysis — roast any World Cup 2026 match, screenshot-ready for sharing</em>
</p>

<p align="center">
  <a href="README.zh.md">中文</a>
</p>

---

## Overview

World Cup 2026 Roast automatically fetches match data (lineups, events, stats) from ESPN and CCTV APIs, then feeds it to a large language model with a savage roast prompt. The result is a 15‑card report covering everything from tactical breakdowns to pickup lines — all designed to be screenshot and shared.

## Screenshots

| Match Summary | Analysis A | Analysis B | Analysis C |
|---|---|---|---|
| ![summary](case/South_Korea_vs_Czechia_summary.png) | ![analysis a](case/South_Korea_vs_Czechia_analysis_a.png) | ![analysis b](case/South_Korea_vs_Czechia_analysis_b.png) | ![analysis c](case/South_Korea_vs_Czechia_analysis_c.png) |

## Features

- **Auto‑discovery** — CCTV match IDs are resolved automatically via the `season_game_list` API; no manual mapping needed.
- **Scoreboard + Timeline + Stats** — The report opens with an at‑a‑glance match summary including score, team logos, events with flag emojis, and key statistics.
- **15 AI‑generated cards** — Roast, Winner Roast, Loser Roast, MVP, Flop, Turning Point, Tactics, Referee, Key Stats, Winner Advice, Loser Advice, Prediction, Pickup Lines, Fake Expert Flex, Life Lesson.
- **4‑section PNG export** — Uses `html2canvas` with a download queue; download individual sections or all at once.
- **Bilingual** —简体中文 / English, switched via Streamlit session state.
- **Retry with fallback** — Tries OpenCode free channel (3 retries), falls back to SiliconFlow if configured.

## Quick Start

### Live Demo

👉 **[fwc2026.streamlit.app](https://fwc2026.streamlit.app)**

### Run Locally

```bash
# 1. Clone
git clone https://github.com/gokuscraper/worldcup26-roast.git
cd worldcup26-roast

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure API key
# Create .streamlit/secrets.toml:
# OPENCODE_API_KEY = "sk-your-opencode-key-here"

# 4. Launch
streamlit run streamlit_app.py
```

### API Keys

| Key | Required | Source |
|---|---|---|
| `OPENCODE_API_KEY` | Yes | [OpenCode](https://opencode.ai) free channel |
| `SILICON_API_KEY` | No (fallback) | [SiliconFlow Console](https://cloud.siliconflow.cn) |

## Project Structure

```
worldcup26-roast/
├── streamlit_app.py          # Home page — match list
├── pages/
│   └── 1_Analysis.py         # Match detail + AI roast report
├── lib/
│   ├── ai.py                 # Roast prompt, API call, retry + fallback
│   ├── match_data.py         # ESPN API fetcher, CCTV ID mapping, team flags
├── locales/
│   ├── zh.json               # Chinese UI strings
│   └── en.json               # English UI strings
├── i18n.py                   # Internationalisation helper
├── logo.svg                  # Brand logo
└── requirements.txt
```

## How It Works

```mermaid
graph LR
    A["Select Match"] --> B["ESPN API"]
    B --> C["Lineups, Events, Stats"]
    C --> D["Scoreboard + Stats UI"]
    D --> E["Click AI Roast"]
    E --> F["Format Prompt + Match Data"]
    F --> G["OpenCode API (3 retries)"]
    G -- "failure" --> H["SiliconFlow Fallback"]
    G --> I["Parse JSON"]
    H --> I
    I --> J["15 Cards + 4 PNG Sections"]
```

1. **Select** — A list of completed World Cup 2026 matches is fetched from ESPN.
2. **Detail** — Clicking a match loads lineups, substitutions, events, and per‑team stats.
3. **Roast** — The user triggers AI analysis. Match data is formatted into a prompt and sent to a language model (OpenCode free channel with retry; SiliconFlow as fallback).
4. **Report** — The returned JSON drives a 15‑card report grouped into 4 screenshot sections.
5. **Share** — Each section can be downloaded as a high‑resolution PNG via `html2canvas`.

## Technical Stack

| Layer | Technology |
|---|---|
| Frontend | [Streamlit](https://streamlit.io) (single‑page app) |
| AI Model | DeepSeek V4 Flash (free) via [OpenCode](https://opencode.ai) + [SiliconFlow](https://siliconflow.cn) fallback |
| Match Data | [ESPN API](https://site.api.espn.com/apis/site/v2/sports/soccer/fifa.world) + [CCTV API](https://cbs-u.sports.cctv.com) |
| Screenshot | [html2canvas](https://html2canvas.hertzen.com) |
| Deployment | [Streamlit Cloud](https://streamlit.io/cloud) |
| License | Apache 2.0 |

## License

[Apache 2.0](LICENSE)
