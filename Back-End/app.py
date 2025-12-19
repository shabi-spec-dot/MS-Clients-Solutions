from flask import Flask, request, jsonify, send_from_directory
import sqlite3
import os

app = Flask(__name__, static_folder="../frontend", template_folder="../frontend")

DB_PATH = "database.db"

# Initialize DB
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# REGISTER
@app.route("/register", methods=["POST"])
def register():
    data = request.json
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO clients (name, email, password) VALUES (?, ?, ?)", (name, email, password))
        conn.commit()
        conn.close()
        return jsonify({"status":"success","message":"Registration Successful!"})
    except sqlite3.IntegrityError:
        return jsonify({"status":"error","message":"Email already exists!"})

# LOGIN
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clients WHERE email=? AND password=?", (email, password))
    user = cursor.fetchone()
    conn.close()

    if user:
        return jsonify({"status":"success","message":"Login Successful!", "name": user[1]})
    else:
        return jsonify({"status":"error","message":"Invalid Credentials!"})

# CONTACT
@app.route("/contact", methods=["POST"])
def contact():
    data = request.json
    return jsonify({
        "status": "success",
        "message": "Message received",
        "name": data.get("name"),
        "email": data.get("email")
    })

# Serve Frontend files
@app.route("/")
def index():
    return send_from_directory("../frontend", "index.html")

@app.route("/dashboard")
def dashboard():
    return send_from_directory("../frontend", "dashboard.html")

if __name__ == "__main__":
    app.run(debug=True)
