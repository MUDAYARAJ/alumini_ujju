from flask import Blueprint, request, jsonify, session
from db import get_cursor, conn

tasks_bp = Blueprint("tasks", __name__)

# @tasks_bp.route("/tasks/add", methods=["POST"])
# def add_task():
#     task = request.json.get("task")
#     cur = get_cursor()
#     cur.execute("INSERT INTO tasks (task_text) VALUES (%s)", (task,))
#     conn.commit()
#     return jsonify({"success": True})


@tasks_bp.route("/tasks/list/global")
def list_global_tasks():
    cur = get_cursor()
    cur.execute("SELECT id, task_text FROM tasks ORDER BY id DESC")
    rows = cur.fetchall()
    return jsonify([{"id": r[0], "text": r[1]} for r in rows])


@tasks_bp.route("/tasks/delete/<id>", methods=["DELETE"])
def delete_task(id):
    cur = get_cursor()
    cur.execute("DELETE FROM tasks WHERE id=%s", (id,))
    conn.commit()
    return jsonify({"success": True})

@tasks_bp.route("/tasks/add", methods=["POST"])
def add_task():
    if "user_name" not in session:
        return jsonify({"success": False, "message": "Login required"}), 401

    data = request.json
    user_name = session["user_name"]
    cur = get_cursor()

    cur.execute(
        "INSERT INTO tasks (user_name, task_text) VALUES (%s, %s)",
        (user_name, data["task"])
    )
    conn.commit()
    return jsonify({"success": True})

