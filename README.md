GitHub Activity Webhook
=======================

Simple Flask app that receives GitHub webhooks, stores events in MongoDB, and shows a UI.

Quick start
-----------
1. Create and activate a Python virtualenv, then install dependencies:

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1   # Windows PowerShell
pip install -r requirements.txt
```

2. Add environment variables in `.env` (project root):

```
MONGO_URI='your-mongo-uri'
DB_NAME='github_events'
```

3. Run the app:

```bash
python run.py
```

App endpoints
-------------
- Home UI: http://127.0.0.1:5000/ (serves the dashboard)
- API: `GET /api/events` — returns recent events JSON
- Webhook: `POST /webhook/github` — GitHub webhook receiver

Project layout
--------------
- `app/` — application package (blueprints, UI, models, services)
- `app/templates/index.html` — frontend dashboard
- `app/static/` — frontend JS/CSS
- `app/webhook/routes.py` — webhook receiver
- `app/routes/api.py` — API for UI
- `app/models/event_model.py` — DB helper
- `app/services/github_parser.py` — payload parsing
- `run.py` — entrypoint that calls `create_app()`

Notes
-----
- The app expects MongoDB credentials in `.env`.
- For GitHub testing, expose `http://127.0.0.1:5000/webhook/github` via ngrok and add that URL as the webhook target.

Example ngrok command:

```bash
ngrok http 5000
```