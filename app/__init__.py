from datetime import datetime , timezone

from flask import Flask, jsonify, request
from markupsafe import escape

app = Flask(__name__)

# in-memory store (TODO: move to a database)
TASKS = []
_next_id = 1


@app.route("/")
def home():
    name = request.args.get("name", "World")
    return f"Hello, {escape(name)}!"


@app.route("/health")
def health():
    return jsonify({"status": "ok", "time": datetime.now(timezone.utc).isoformat()})


@app.route("/tasks", methods=["GET", "POST"])
def tasks():
    global _next_id
    if request.method == "POST":
        data = request.get_json()
        tags = list(dict.fromkeys(data.get("tags",[])))  # remove duplicate tags
        task = {"id": _next_id, "title": data["title"], "tags": tags}
        _next_id += 1
        TASKS.append(task)
        return jsonify(task), 201
    return jsonify(TASKS)
