# AI-Based Cybersecurity Monitoring and Analysis Web Application

A demo Security Operations Center (SOC) web app powered by multiple AI/ML agents that monitor, detect, analyze, and recommend responses to cyber threats in simulated network/log/user-behavior data.

## Features

- **Monitoring Agent** — ingests simulated network traffic and system logs.
- **Detection Agent** — runs Random Forest (supervised) + Isolation Forest (anomaly) ensemble.
- **Intelligence Agent** — NLP-style keyword scoring against threat indicators.
- **Risk Agent** — combines model outputs into a 0–100 risk score.
- **Response Agent** — recommends actions (BLOCK / ALERT / MONITOR / SAFE).
- **Web Dashboard** — Flask + HTML/JS UI showing live alerts, risk score, and event feed.

## Methodology

1. Data Collection (simulated network + logs + user activity)
2. Preprocessing
3. Feature Engineering
4. Model Development (Random Forest, Isolation Forest)
5. Ensemble System
6. Multi-Agent Design
7. Decision Engine
8. Web Application
9. Testing & Deployment

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python train.py        # trains and saves models into models/
python app.py          # starts Flask on http://127.0.0.1:5000
```

## Project Structure

```
ai-cybersec-soc/
├── app.py                 # Flask entrypoint
├── train.py               # Trains and persists ML models
├── requirements.txt
├── agents/
│   ├── monitoring.py      # Generates / ingests events
│   ├── detection.py       # Loads models, predicts threat
│   ├── intelligence.py    # NLP/keyword threat-intel scoring
│   ├── risk.py            # Risk score aggregator
│   └── response.py        # Recommended action engine
├── models/                # Trained .joblib artifacts (gitignored)
├── data/
│   └── simulate.py        # Synthetic event generator
├── templates/
│   └── index.html         # Dashboard UI
└── static/
    ├── app.js
    └── style.css
```

## Team / Branches

- `main` — stable demo
- `ruphakvarmaa`
- `niventhara`
- `sabareeswar`
- `sanjay-g`

## Disclaimer

This is an academic / demo project. It uses synthetic data and is not intended for production security use.
