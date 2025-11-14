from flask import Flask, g, render_template, abort
import sqlite3, os

DB_PATH = os.path.join(os.path.dirname(__file__), "students.db")
SQL_SCHEMA = os.path.join(os.path.dirname(__file__), "db_init.sql")

app = Flask(__name__)

def get_db():
    db = getattr(g, "_database", None)
    if db is None:
        need_init = not os.path.exists(DB_PATH)
        db = g._database = sqlite3.connect(DB_PATH)
        db.row_factory = sqlite3.Row
        if need_init:
            init_db(db)
    return db

def init_db(db):
    with open(SQL_SCHEMA, "r", encoding="utf-8") as f:
        sql = f.read()
    db.executescript(sql)
    db.commit()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, "_database", None)
    if db is not None:
        db.close()

@app.route("/")
def index():
    db = get_db()
    students = db.execute("SELECT id, roll, name, department, year FROM students ORDER BY roll").fetchall()
    return render_template("index.html", students=students)

@app.route("/student/<int:student_id>")
def student(student_id):
    db = get_db()
    s = db.execute("SELECT id, roll, name, department, year FROM students WHERE id = ?", (student_id,)).fetchone()
    if not s:
        abort(404)
    marks = db.execute('''
        SELECT m.id, subj.name AS subject, subj.code AS code, m.marks, m.semester, subj.credits
        FROM marks m JOIN subjects subj ON m.subject_id = subj.id
        WHERE m.student_id = ?
        ORDER BY m.semester, subj.id
    ''', (student_id,)).fetchall()
    # simple GPA per semester (assume out of 100 -> grade points out of 10 scaled by credit)
    sems = {}
    for row in marks:
        sem = row["semester"]
        sems.setdefault(sem, {"total_points":0.0, "total_credits":0.0, "rows": []})
        # grade point = marks / 10
        gp = row["marks"] / 10.0
        points = gp * row["credits"]
        sems[sem]["total_points"] += points
        sems[sem]["total_credits"] += row["credits"]
        sems[sem]["rows"].append(row)
    # compute GPA
    for sem, data in sems.items():
        if data["total_credits"] > 0:
            data["gpa"] = round(data["total_points"] / data["total_credits"], 2)
        else:
            data["gpa"] = None
    return render_template("student.html", student=s, sems=sems)

if __name__ == "__main__":
    app.run(debug=True)
