from flask import Flask, request, jsonify
import sqlite3
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def get_db_connection():
    conn = sqlite3.connect('students.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/init', methods=['GET'])
def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER
        )
    ''')
    conn.commit()
    conn.close()
    return "Database Initialized"

@app.route('/add', methods=['POST'])
def add_student():
    data = request.get_json()
    name = data['name']
    age = data['age']

    conn = get_db_connection()
    conn.execute(
        'INSERT INTO students (name, age) VALUES (?, ?)',
        (name, age)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Student Added Successfully"})

@app.route('/students', methods=['GET'])
def get_students():
    conn = get_db_connection()
    students = conn.execute('SELECT * FROM students').fetchall()
    conn.close()

    result = []
    for s in students:
        result.append({
            "id": s["id"],
            "name": s["name"],
            "age": s["age"]
        })

    return jsonify(result)

# 🔹 favicon error fix
@app.route('/favicon.ico')
def favicon():
    return "", 204

if __name__ == '__main__':
    app.run(debug=True)
