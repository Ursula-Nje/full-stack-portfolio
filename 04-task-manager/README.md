# Task Manager

A full-stack task manager: a Flask REST API backend with a React frontend
(CRUD operations, status toggling, filtering).

## Stack
Python (Flask), React, Fetch API

## Structure
- `backend/app.py` — REST API (GET/POST/PUT/DELETE /tasks)
- `frontend/index.html` — React app (via CDN, no build step needed) that
  consumes the API

## Run it
```bash
cd backend
pip install flask flask-cors
python app.py
# API runs on http://localhost:5000
```
Then open `frontend/index.html` in a browser (make sure the backend is running).

## Why I built this
A classic CRUD app to demonstrate connecting a React frontend to a Python
REST API — the same pattern used in most real-world full-stack apps.
