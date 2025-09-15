# API Data Exporter (Python · FastAPI · CSV/Excel)

A ready-to-use scaffold to fetch data from external APIs, export to CSV/Excel, and provide a REST download endpoint.  
Built with **Python 3.11, FastAPI, Pandas, Docker**.  
Just plug in your API and get data in minutes.

---

## ✨ Features
- 🔌 **Pluggable Providers** – swap APIs with minimal code (`src/providers/`)
- 📊 **CSV & Excel Export** – via Pandas
- 🌐 **REST API** – download data at `/download?provider=open_meteo&format=csv|xlsx`
- ⏰ **Optional Scheduler** – daily auto export with APScheduler
- 🐳 **Dockerized** – one command to run anywhere

---

## 🚀 Quick Start (Local)

```bash
# clone project
git clone https://github.com/qingfan007/api-data-exporter.git

# setup venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# run CLI: fetch & save data
python main.py fetch --provider open_meteo --out data/weather.csv
python main.py fetch --provider open_meteo --out data/weather.xlsx --xlsx

# run API server
uvicorn server:app --reload --port 8000
# open in browser:
# http://127.0.0.1:8000/download?provider=open_meteo&format=csv
```

## 🐳 Run with Docker
```bash
docker compose up --build

Then open 
Health check → http://127.0.0.1:8000/health
Download CSV → http://127.0.0.1:8000/download?provider=open_meteo&format=csv
```
## 📂 Project Layout
```bash
api-data-exporter/
├─ README.md
├─ requirements.txt
├─ docker-compose.yml
├─ Dockerfile
├─ main.py          # CLI tool
├─ server.py        # FastAPI app
└─ src/
   ├─ api_client.py
   ├─ csv_writer.py
   ├─ scheduler.py
   └─ providers/
      ├─ __init__.py
      └─ open_meteo.py

```
## ⏰ Scheduler
You can configure the schedule via .env — either CRON or interval mode.
```bash
SCHEDULE_ENABLED=true

# Option A: Interval (seconds)
SCHEDULE_INTERVAL_SECONDS=60    # run every 60 seconds

# Option B: Cron (UTC timezone)
# SCHEDULE_CRON=*/5 * * * *     # run every 5 minutes

DEFAULT_PROVIDER=open_meteo
OUTPUT_DIR=data

```