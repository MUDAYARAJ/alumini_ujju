from flask import Blueprint, request, jsonify, session
import bcrypt
from db import get_cursor, conn

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.json
    cur = get_cursor()

    hashed = bcrypt.hashpw(data["password"].encode(), bcrypt.gensalt()).decode()


    cur.execute(
        "INSERT INTO users (name, email, password) VALUES (%s, %s, %s) RETURNING id",
        (data["name"], data["email"], hashed)
    )
    conn.commit()
    return jsonify({"success": True})


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    cur = get_cursor()
    cur.execute("SELECT id, name, password FROM users WHERE email=%s", (data["email"],))
    row = cur.fetchone()

    if not row or not bcrypt.checkpw(data["password"].encode(), row[2].encode()):
        return jsonify({"success": False, "message": "Invalid credentials"})

    session["user_name"] = data["email"]
    return jsonify({"success": True, "name": row[1]})
