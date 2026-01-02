from flask import Flask, jsonify

app = Flask(__name__)

# Root route
@app.route("/")
def index():
    return "Student Backend API is Active"

# Student details list
students = [
    {
        "name": "Ravi",
        "department": "CSE",
        "year": 2,
        "email": "ravi@gmail.com"
    },
    {
        "name": "Anita",
        "department": "ECE",
        "year": 3,
        "email": "anita@gmail.com"
    }
]

# Route for student data
@app.route("/students")
def fetch_students():
    response = {
        "message": "Student data fetched successfully",
        "count": len(students),
        "data": students
    }
    return jsonify(response)

if __name__ == "__main__":
    app.run(debug=True)
