from flask import Flask, render_template, request, redirect, jsonify
import mysql.connector

app = Flask(__name__)


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",          
        password="123",       
        database="flask_crud" 
    )

@app.route('/')
def index():
    return render_template('test.html')

@app.route('/add', methods=['POST'])
def add_student():
    if request.is_json:
        data = request.get_json()
        name = data.get('name')
        email = data.get('email')
        age = data.get('age')
        gender = data.get('gender')
    else:
        name = request.form.get('name')
        email = request.form.get('email')
        age = request.form.get('age')
        gender = request.form.get('gender')

    if not all([name, email, age, gender]):
        return jsonify({"error": "Missing fields"}), 400

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO students (name, email, age, gender) VALUES (%s, %s, %s, %s)",
        (name, email, age, gender)
    )
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"message": "Student added successfully"}), 201

@app.route('/get_students', methods=['GET'])
def get_students():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)  
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(students)


if __name__ == '__main__':
    app.run(debug=True)
