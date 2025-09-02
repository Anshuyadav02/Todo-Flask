from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///todo.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)             
    name = db.Column(db.String(100), nullable=False)         
    age = db.Column(db.Integer, nullable=False)              
    email = db.Column(db.String(120), unique=True, nullable=False)  
    password = db.Column(db.String(200), nullable=False)     
    gender = db.Column(db.String(10), nullable=False)       

# ---------------- Home Page -----------------
@app.route("/")
def index():
    return render_template("registration.html")

# ---------------- CREATE -----------------
@app.route("/api/create", methods=["POST"])
def create_user():
    name = request.form["name"]
    age = request.form["age"]
    email = request.form["email"]
    password = request.form["password"]
    gender = request.form["gender"]

    new_user = Todo(name=name, age=age, email=email, password=password, gender=gender)
    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "User created successfully"})

# ---------------- READ -----------------
@app.route("/api/users")
def api_users():
    all_users = Todo.query.all()
    data = []
    for u in all_users:
        data.append({
            "id": u.id,
            "name": u.name,
            "age": u.age,
            "email": u.email,
            "password": u.password,
            "gender": u.gender
        })
    return jsonify(data)

# ---------------- UPDATE -----------------
@app.route("/api/update/<int:id>", methods=["POST"])
def update_user(id):
    user = Todo.query.get_or_404(id)

    user.name = request.form.get("name", user.name)
    user.age = request.form.get("age", user.age)
    user.email = request.form.get("email", user.email)
    user.password = request.form.get("password", user.password)
    user.gender = request.form.get("gender", user.gender)

    db.session.commit()
    return jsonify({"message": "User updated successfully"})

# ---------------- DELETE -----------------
@app.route("/api/delete/<int:id>", methods=["DELETE"])
def delete_user(id):
    user = Todo.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "User deleted successfully"})

# ---------------- MAIN -----------------
if __name__ == "__main__":
    with app.app_context():
        db.create_all()   
    app.run(debug=True)
