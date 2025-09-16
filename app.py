from flask import Flask

app = Flask(__name__)

@app.route("/")
def todo_list():
    tasks = [
        {"task": "Buy milk", "deadline": "Tomorrow"},
        {"task": "Learn Git", "deadline": "This week"},
        {"task": "Practice Python", "deadline": "No deadline"}
    ]
    html = "<h2>My Todo List</h2><ul>"
    for t in tasks:
        html += f"<li>{t['task']} - <b>{t['deadline']}</b></li>"
    html += "</ul>"
    return html

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
