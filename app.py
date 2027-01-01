
from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

def connect_db():
    return sqlite3.connect("students.db")

def initialize_database():
    con = connect_db()
    con.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)
    con.commit()
    con.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/students", methods=["GET"])
def get_students():
    con = connect_db()
    students = con.execute(
        "SELECT * FROM students"
    ).fetchall()
    con.close()
    return jsonify(students)

@app.route("/add", methods=["POST"])
def add_student():
    data = request.get_json()

    name = data.get("name", "").strip()
    course = data.get("course", "").strip()

    if not name or not course:
        return jsonify({"error": "Enter all details"}), 400

    con = connect_db()
    con.execute(
        "INSERT INTO students (name, course) VALUES (?, ?)",
        (name, course)
    )
    con.commit()
    con.close()

    return jsonify({"message": "Student added successfully"})

@app.route("/health")
def health():
    return jsonify({"status": "running"})

if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000)
