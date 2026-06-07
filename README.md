# ExelManage API 🔧

FastAPI backend for ExelManage — parses Excel/CSV files and returns real business analysis using Pandas.

## What it does
- Accepts `.xlsx`, `.xls`, `.csv` file uploads
- Cleans currency symbols (`$`, `£`, `€`)
- Calculates totals, averages, top/worst performers
- Detects monthly trends if date column exists
- Returns a plain-English verdict

## Tech Stack
- Python 3.12
- FastAPI
- Pandas
- openpyxl

## Getting Started

```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux

pip install -r requirements.txt
uvicorn main:app --reload
```

API runs on [http://127.0.0.1:8000](http://127.0.0.1:8000)

Docs available at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Architecture
exelmanage-api/
├── main.py          # FastAPI app + CORS
├── routers/         # POST /analyse endpoint
├── domain/          # parser.py + analyser.py
└── models/          # Pydantic schemas

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/analyse` | Upload file → get analysis |
