"""
Task Manager API
A simple Flask REST API for managing tasks (in-memory storage).
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from itertools import count

app = Flask(__name__)
CORS(app)

tasks = {}
id_counter = count(1)


def seed():
    for title, done in [("Set up GitHub portfolio", False),
                         ("Prep for interview", True)]:
        tid = next(id_counter)
        tasks[tid] = {"id": tid, "title": title, "done": done}


seed()


@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(list(tasks.values()))


@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json(force=True)
    title = data.get("title", "").strip()
    if not title:
        return jsonify({"error": "title is required"}), 400
    tid = next(id_counter)
    task = {"id": tid, "title": title, "done": False}
    tasks[tid] = task
    return jsonify(task), 201


@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    if task_id not in tasks:
        return jsonify({"error": "not found"}), 404
    data = request.get_json(force=True)
    tasks[task_id].update({k: v for k, v in data.items() if k in ("title", "done")})
    return jsonify(tasks[task_id])


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    if task_id not in tasks:
        return jsonify({"error": "not found"}), 404
    del tasks[task_id]
    return "", 204


if __name__ == "__main__":
    app.run(debug=True, port=5000)
