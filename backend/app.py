from flask import Flask, request,jsonify
from flask_cors import CORS
from models import db,Student

app = Flask(__name__)
CORS(app)

app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///students.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return {"message":"Student Management Backend Running"}

@app.route("/students", methods=["POST"])
def add_student():
    data=request.get_json()

    student=Student(
        name=data["name"],
        roll_number=data["roll_number"],
        department=data["department"],
        email=data["email"]
    )
    db.session.add(student)
    db.session.commit()
    return jsonify({"message":"Student added successfully", "student": student.to_dict()}), 201

@app.route("/students", methods=["GET"])
def get_students():
    students=Student.query.all()
    return jsonify([student.to_dict() for student in students])

@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    student=Student.query.get(id)
    if not student:
        return jsonify({"message":"Student not found"}), 404

    data=request.get_json()
    student.name=data["name"]
    student.roll_number=data["roll_number"]
    student.department=data["department"]
    student.email=data["email"]

    db.session.commit()
    return jsonify({"message":"Student updated successfully", "student": student.to_dict()})

@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):
    student=Student.query.get(id)
    if not student:
        return jsonify({"message":"Student not found"}), 404

    db.session.delete(student)
    db.session.commit()
    return jsonify({"message":"Student deleted successfully"})
if __name__ == "__main__":
    app.run(debug=True)