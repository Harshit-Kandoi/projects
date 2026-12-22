# Flask to-do list

A small to-do site: add, edit and delete tasks, stored with SQLAlchemy.

## Files

| Path | What it holds |
|---|---|
| `app.py` | Routes and the `Todo` model |
| `templates/` | Pages |
| `static/` | CSS and JavaScript |

## Run it

```bash
git clone https://github.com/Harshit-Kandoi/projects.git
cd "projects/web/flask-todo"
pip install flask flask-sqlalchemy
python -c "from app import app, db; app.app_context().push(); db.create_all()"
python app.py
```

Then open http://127.0.0.1:8000.

---
[← All projects](../../README.md)
