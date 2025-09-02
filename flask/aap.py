from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database config
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# Table
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10), nullable=False)

# -------- ROUTES -------- #

# UI page (frontend)
@app.route("/")
def index():
    return render_template("index.html")

# API route to add data
@app.route("/api/add", methods=["POST"])
def api_add():
    data = request.get_json()
    new_student = Student(
        name=data["name"],
        email=data["email"],
        age=data["age"],
        gender=data["gender"]
    )
    db.session.add(new_student)
    db.session.commit()
    return jsonify({"message": "Student added successfully!"})

# API route to fetch all data
@app.route("/api/students")
def api_students():
    students = Student.query.all()
    result = [
        {
            "id": s.id,
            "name": s.name,
            "email": s.email,
            "age": s.age,
            "gender": s.gender
        }
        for s in students
    ]
    return jsonify(result)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=8000)
