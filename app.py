from flask import Flask, jsonify, request, render_template
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE
    )
    """)
    conn.commit()
    conn.close()

init_db()

def query_db(query, args=(), one=False):
    conn = sqlite3.connect("users.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute(query, args)
    rows = cursor.fetchall()
    conn.commit()
    conn.close()
    return (rows[0] if rows else None) if one else rows

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/users", methods=["GET"])
def get_users():
    rows = query_db("SELECT * FROM users")
    users = [dict(row) for row in rows]
    return jsonify(users)

@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    row = query_db("SELECT * FROM users WHERE id = ?", (user_id,), one=True)
    if row is None:
        return jsonify({"error": "Пользователь не найден"}), 404
    return jsonify(dict(row))

@app.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()

    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "Неверные данные"}), 400

    try:
        query_db("INSERT INTO users (name, email) VALUES (?, ?)",
                 (data["name"], data["email"]))
        return jsonify({"message": "Пользователь успешно добавлен"}), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "Пользователь с таким Эл. почта уже существует"}), 400


if __name__ == "__main__":
    app.run(debug=True)