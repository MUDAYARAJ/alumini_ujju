from flask import Blueprint, request, jsonify, session
from db import get_cursor, conn

profile_bp = Blueprint("profile", __name__)

@profile_bp.route("/profile/save", methods=["POST"])
def save_profile():
    if "user_name" not in session:
        return jsonify({"success": False, "message": "Not logged in"})

    data = request.json
    cur = get_cursor()

    cur.execute(
        "DELETE FROM profiles WHERE user_name=%s", (session["user_name"],)
    )

    cur.execute(
        "INSERT INTO profiles (user_name, full_name, bio, role) VALUES (%s, %s, %s, %s)",
        (session["user_name"], data["name"], data["bio"], data["role"])
    )

    conn.commit()
    return jsonify({"success": True})


@profile_bp.route("/profiles/alumni")
def get_alumni():
    cur = get_cursor()
    cur.execute("SELECT full_name, email, bio FROM profiles JOIN users ON users.id=profiles.user_name WHERE role='alumni'")
    return jsonify(cur.fetchall())


@profile_bp.route("/profiles/students")
def get_students():
    cur = get_cursor()
    cur.execute("SELECT full_name, email, bio FROM profiles JOIN users ON users.id=profiles.user_name WHERE role='student'")
    return jsonify(cur.fetchall())
