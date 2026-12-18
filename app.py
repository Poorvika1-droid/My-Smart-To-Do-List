
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

tasks = []
next_id = 1

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Smart To-Do App</title>
    <style>
        body {
            font-family: Arial;
            background: #f2f4f8;
            text-align: center;
            padding: 30px;
        }

        .container {
            background: white;
            max-width: 600px;
            margin: auto;
            padding: 25px;
            border-radius: 12px;
        }

        input {
            padding: 10px;
            width: 60%;
        }

        button {
            padding: 10px;
            cursor: pointer;
            border: none;
            border-radius: 5px;
        }

        .complete {
            background: #d4edda;
        }

        .delete {
            background: #f8d7da;
        }

        .done {
            text-decoration: line-through;
            color: gray;
        }

        li {
            margin: 15px;
            list-style: none;
        }
    </style>
</head>
<body>

<div class="container">
    <h1>My Smart To-Do List</h1>

    <form method="POST" action="/add">
        <input type="text" name="task"
               placeholder="Enter a task" required>
        <button type="submit">Add Task</button>
    </form>

    <h2>My Tasks</h2>

    <ul>
        {% for task in tasks %}
            <li>
                <span class="{{ 'done' if task.completed else '' }}">
                    {{ task.name }}
                </span>

                {% if not task.completed %}
                <form method="POST"
                      action="/complete/{{ task.id }}"
                      style="display:inline">
                    <button class="complete">Complete</button>
                </form>
                {% endif %}

                <form method="POST"
                      action="/delete/{{ task.id }}"
                      style="display:inline">
                    <button class="delete">Delete</button>
                </form>
            </li>
        {% else %}
            <p>No tasks yet. Add your first task!</p>
        {% endfor %}
    </ul>

    <p>Total Tasks: {{ tasks|length }}</p>
    <p>Completed: {{ tasks|selectattr('completed')|list|length }}</p>
</div>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML, tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    global next_id

    task_name = request.form.get("task", "").strip()

    if task_name:
        tasks.append({
            "id": next_id,
            "name": task_name,
            "completed": False
        })
        next_id += 1

    return redirect("/")


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            break

    return redirect("/")


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    tasks[:] = [
        task for task in tasks
        if task["id"] != task_id
    ]

    return redirect("/")


@app.route("/health")
def health():
    return "OK", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
