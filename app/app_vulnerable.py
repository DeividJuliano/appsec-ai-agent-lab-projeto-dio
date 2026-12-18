from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("users.db")
    return conn

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username", "")
    password = data.get("password", "")

    conn = get_db()
    cursor = conn.cursor()

    # VULNERÁVEL: Concatenação direta da entrada do usuário na query SQL
    query = f"SELECT id, username FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()

    if user:
        return jsonify({"status": "success", "user": user[1]}), 200
    return jsonify({"status": "unauthorized"}), 401

if __name__ == "__main__":
    app.run(debug=False)
