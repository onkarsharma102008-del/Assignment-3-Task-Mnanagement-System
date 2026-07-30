from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create Database
def init_db():
    conn = sqlite3.connect("task.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        description TEXT,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/add", methods=["GET", "POST"])
def add_task():
    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]

        conn = sqlite3.connect("task.db")
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO tasks(title, description, status) VALUES(?,?,?)",
            (title, description, "Pending")
        )

        conn.commit()
        conn.close()

        return redirect("/tasks")

    return render_template("add_task.html")


@app.route("/tasks")
def view_tasks():
    conn = sqlite3.connect("task.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM tasks")
    tasks = cur.fetchall()

    conn.close()

    return render_template("view_tasks.html", tasks=tasks)


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_task(id):

    conn = sqlite3.connect("task.db")
    cur = conn.cursor()

    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        status = request.form["status"]

        cur.execute(
            "UPDATE tasks SET title=?, description=?, status=? WHERE id=?",
            (title, description, status, id)
        )

        conn.commit()
        conn.close()

        return redirect("/tasks")

    cur.execute("SELECT * FROM tasks WHERE id=?", (id,))
    task = cur.fetchone()

    conn.close()

    return render_template("edit_task.html", task=task)


@app.route("/delete/<int:id>")
def delete_task(id):

    conn = sqlite3.connect("task.db")
    cur = conn.cursor()

    cur.execute("DELETE FROM tasks WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect("/tasks")


if __name__ == "__main__":
    app.run(debug=True)