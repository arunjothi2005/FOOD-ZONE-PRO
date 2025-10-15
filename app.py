from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS to allow frontend requests

# Dummy user data for authentication
users = {
    "user@example.com": "password123",
    "admin@example.com": "adminpass"
}

# Home route to prevent 404 errors
@app.route('/')
def home():
    return "Flask Backend is Running!"

# Login API route
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Missing email or password"}), 400

    if email in users and users[email] == password:
        return jsonify({"message": "Login successful", "status": "success"}), 200
    else:
        return jsonify({"error": "Invalid credentials", "status": "failed"}), 401

if __name__ == '__main__':
    app.run(debug=True, port=5000)
