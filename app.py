from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {"name": "Rahul", "score": 85},
    {"name": "Arun", "score": 75},
    {"name": "Priya", "score": 90},
    {"name": "Sneha", "score": 80},
    {"name": "Kiran", "score": 70}
]


@app.route("/api/students", methods=["GET"])
def get_students():
    return jsonify(students)


@app.route("/")
def home():
    return "Welcome to Student Scores API"


if __name__ == "__main__":
    app.run(debug=True)
