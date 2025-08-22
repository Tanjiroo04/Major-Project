# Online Food Ordering System (Flask + SQLite)

Simple full-stack web app for diploma mini-projects.

## Quickstart

```bash
# 1) Create virtual environment (Windows PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1

# On macOS/Linux:
# python3 -m venv .venv
# source .venv/bin/activate

# 2) Install deps
pip install -r requirements.txt

# 3) Initialize database with sample data
python init_db.py

# 4) Run dev server
python app.py
```

Open http://127.0.0.1:5000

- User features: browse menu, add to cart, checkout (COD).
- Admin features: login (password: `admin`), view orders, update status.

## Deploy (Render.com quick notes)
- Create a new Web Service, build command: `pip install -r requirements.txt`
- Start command: `python app.py`

