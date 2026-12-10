
from flask import Flask, request, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "Keshav", "course": "CSE"},
    {"id": 2, "name": "Rahul", "course": "CSE"}
]

@app.route("/")
def home():
    return jsonify({
        "message": "Student Management System is running!",
        "status": "Success"
    })

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()

    if not data or not data.get("name") or not data.get("course"):
        return jsonify({"error": "Name and course are required"}), 400

    student = {
        "id": max([s["id"] for s in students], default=0) + 1,
        "name": data["name"],
        "course": data["course"]
    }

    students.append(student)
    return jsonify(student), 201

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
