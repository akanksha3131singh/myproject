from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

tasks = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add_task', methods=['POST'])
def add_task():
    data = request.json
    task = {
        "name": data["name"],
        "category": data["category"],
        "time": 0,
        "running": False,
        "startTime": None,
        "history": []
    }
    tasks.append(task)
    return jsonify({"success": True})

@app.route('/update_task', methods=['POST'])
def update_task():
    data = request.json
    idx = data["index"]
    task = tasks[idx]

    if data["action"] == "toggle":
        if task["running"]:
            end = datetime.now().timestamp()*1000
            elapsed = end - task["startTime"]
            task["time"] += elapsed
            task["running"] = False
            task["history"].append({"start": task["startTime"], "end": end, "duration": elapsed})
            task["startTime"] = None
        else:
            task["running"] = True
            task["startTime"] = datetime.now().timestamp()*1000
    elif data["action"] == "reset":
        task["time"] = 0
        task["running"] = False
        task["startTime"] = None
        task["history"] = []
    elif data["action"] == "delete":
        tasks.pop(idx)
    return jsonify({"success": True})

@app.route('/get_tasks')
def get_tasks():
    return jsonify(tasks)

if __name__ == "__main__":
    app.run(debug=True)
