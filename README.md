# Student Result Management System

**Tech stack:** Python (Flask) + SQLite (SQL).

## What’s included
- `app.py` — Flask application (simple UI to view students and their marks)
- `db_init.sql` — SQL schema and sample data (creates tables and inserts sample rows)
- `requirements.txt` — Python dependencies
- `templates/` — HTML templates (index and student view)
- `static/style.css` — basic styling
- `queries.sql` — useful SQL queries for analysis
- `.gitignore` and `README.md` (this file)

## How to run (Linux / macOS / Windows - WSL recommended)

1. Create a virtual environment and activate it:
```bash
python -m venv venv
# Linux / macOS
source venv/bin/activate
# Windows (PowerShell)
venv\Scripts\Activate.ps1
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Initialize the database and run the app:
```bash
# The Flask app will create the SQLite DB from db_init.sql automatically on first run
python app.py
```

4. Open your browser at `http://127.0.0.1:5000`

## Project structure
```
student_result_system/
├─ app.py
├─ db_init.sql
├─requirements.txt
├─ queries.sql
├─ templates/
|  ├─ index.html
|  └─ student.html
├─ static/
|  └─ style.css
└─ .gitignore
```

## Notes
- The database used is SQLite for portability. If you want to use MySQL/Postgres, update `app.py` connection logic and run the schema in your DB.
- `db_init.sql` includes sample data for 30 students and 5 subjects across 2 semesters.
