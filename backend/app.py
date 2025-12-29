from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

# ---------------------------------------
# MySQL Database Configuration
# ---------------------------------------
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "1234",     # change to your MySQL password
    "database": "saiket_db"
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

# ---------------------------------------
# Register User API
# ---------------------------------------
@app.route("/register", methods=["POST"])
def register():
    data = request.json
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    if not name or not email or not password:
        return jsonify({"message": "All fields are required"}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
            (name, email, password)
        )

        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({"message": "Signup successful"})

    except mysql.connector.IntegrityError:
        return jsonify({"message": "Email already exists"}), 409


# ---------------------------------------
# Login User API
# ---------------------------------------
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE email=%s AND password=%s",
        (email, password)
    )

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user:
        return jsonify({"message": "Login successful"})
    else:
        return jsonify({"message": "Invalid email or password"}), 401


# ---------------------------------------
# Save Dashboard Data API
# ---------------------------------------
@app.route("/save", methods=["POST"])
def save_data():
    data = request.json
    title = data.get("title")

    if not title:
        return jsonify({"message": "Title is required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO data (title) VALUES (%s)",
        (title,)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "Data saved successfully"})


# ---------------------------------------
# Fetch Dashboard Data API
# ---------------------------------------
@app.route("/fetch", methods=["GET"])
def fetch_data():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM data")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(rows)


# ---------------------------------------
# Run Flask Server
# ---------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
