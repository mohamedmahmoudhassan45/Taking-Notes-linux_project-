from flask import Flask, request, render_template_string
import pymysql

app = Flask(__name__)

db = pymysql.connect(
    host="localhost",
    user="root",
    password="mohamed20210436@#",
    database="notesdb",
    autocommit=True
)

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Notes App</title>
</head>
<body>
    <h2>Note Taking App</h2>
    <form method="post">
        <textarea name="content" rows="4" cols="50"></textarea><br>
        <button type="submit">Save Note</button>
    </form>

    <h3>Saved Notes:</h3>
    {% for note in notes %}
        <p><b>{{note[2]}}</b><br>{{note[1]}}</p>
        <hr>
    {% endfor %}
</body>
</html>
"""

@app.route("/", methods=["GET","POST"])
def index():
    with db.cursor() as cur:
        if request.method == "POST":
            cur.execute("INSERT INTO notes(content) VALUES(%s)",
                        (request.form["content"],))

        cur.execute("SELECT * FROM notes ORDER BY id DESC")
        notes = cur.fetchall()

    return render_template_string(html, notes=notes)

app.run(host="0.0.0.0", port=80)
