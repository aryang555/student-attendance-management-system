
from flask import Flask, request, redirect, render_template_string
import sqlite3

app = Flask(__name__)

def database():
    con = sqlite3.connect("students.db")
    con.row_factory = sqlite3.Row
    return con

with database() as con:
    con.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll TEXT UNIQUE NOT NULL,
            marks INTEGER DEFAULT 0,
            attendance INTEGER DEFAULT 0
        )
    """)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Student Management System</title>
<style>
body {font-family:Arial;background:#eef2f7;padding:25px;}
.container {max-width:850px;margin:auto;background:white;padding:25px;border-radius:12px;}
h1 {color:#234b83;}
input,button {padding:11px;margin:6px;border-radius:5px;}
button {background:#2457a7;color:white;border:0;}
table {width:100%;margin-top:20px;border-collapse:collapse;}
td,th {padding:12px;border:1px solid #ddd;text-align:center;}
</style>
</head>
<body>
<div class="container">
<h1>Student Management Dashboard</h1>
<h3>Add New Student</h3>
<form action="/add" method="POST">
<input name="name" placeholder="Student Name" required>
<input name="roll" placeholder="Roll Number" required>
<button>Add Student</button>
</form>
<h3>Student Records</h3>
<table>
<tr><th>Name</th><th>Roll No.</th><th>Marks</th><th>Attendance</th></tr>
{% for s in students %}
<tr>
<td>{{s.name}}</td><td>{{s.roll}}</td>
<td>{{s.marks}}</td><td>{{s.attendance}}%</td>
</tr>
{% endfor %}
</table>
<h3>Update Marks and Attendance</h3>
<form action="/update" method="POST">
<input name="roll" placeholder="Roll Number" required>
<input name="marks" type="number" min="0" max="100" placeholder="Marks" required>
<input name="attendance" type="number" min="0" max="100" placeholder="Attendance %" required>
<button>Update Record</button>
</form>
</div>
</body>
</html>
"""

@app.route("/")
def home():
    with database() as con:
        students = con.execute("SELECT * FROM students").fetchall()
    return render_template_string(HTML, students=students)

@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    roll = request.form["roll"]
    try:
        with database() as con:
            con.execute(
                "INSERT INTO students (name, roll) VALUES (?, ?)",
                (name, roll)
            )
    except sqlite3.IntegrityError:
        return "Roll number already exists. Go back and try again."
    return redirect("/")

@app.route("/update", methods=["POST"])
def update():
    roll = request.form["roll"]
    marks = request.form["marks"]
    attendance = request.form["attendance"]
    with database() as con:
        con.execute(
            "UPDATE students SET marks=?, attendance=? WHERE roll=?",
            (marks, attendance, roll)
        )
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
  
