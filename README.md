# Exskilence Project — Food Delivery

Flask-based Online Food Delivery Platform.

## Project structure

- `models/` — Database models (to be added in later tasks)
- `routes/` — Flask route handlers
- `utils/` — Utility functions
- `errors/` — Custom error handlers
- `static/` — CSS, JS, images (`static/css/`, `static/js/`)
- `templates/` — Jinja2 templates (base, navbar, footer)
- `config.py` — Application configuration
- `extensions.py` — Flask extensions initialization
- `app.py` — Application entry point

## Setup

1. From the repository root (`food_delivery_naive/`), activate the virtual environment:
   ```bash
   source venv/bin/activate
   ```
2. From the repo root, install dependencies:
   ```bash
   pip install -r exskilence_project/requirements.txt
   ```
3. In `exskilence_project/`, ensure `.env` exists with `SECRET_KEY` and optionally `DEBUG`.
4. Run the app from the repo root (with venv active) or from `exskilence_project/`.

## Run

From the repository root with venv activated:

```bash
source venv/bin/activate
cd exskilence_project && python app.py
```

Or from `exskilence_project/` after activating venv from repo root:

```bash
python app.py
```

Then open http://127.0.0.1:5000/
