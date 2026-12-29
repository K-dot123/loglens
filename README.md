# LogLens

A Python tool that reads SSH login logs and flags suspicious activity.

## What it detects
- **Brute force:** 5 or more failed logins from one IP within 10 minutes
- **Success after failures:** a login that works after 5 or more failed tries
- **Many usernames:** one IP trying 3 or more different usernames

![LogLens showing all three alerts](docs/alerts.png)

## Built with
Python, FastAPI, SQLite, Pytest

## Run it (Windows)
```powershell
git clone https://github.com/K-dot123/loglens.git
cd loglens
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs and upload `attack.log` (made-up sample data).

## Run the tests
```powershell
python -m pytest
```

## Current limits
- Only reads SSH password logins
- Assumes all entries are from 2026
- The last two rules check the whole file, not a time window