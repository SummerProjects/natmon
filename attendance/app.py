from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "attendance-secret-key"

USERNAME = "admin"
PASSWORD = "admin123"

attendance_data = [
    {"date": "21 Jul 2026", "status": "Present"},
    {"date": "20 Jul 2026", "status": "Present"},
    {"date": "19 Jul 2026", "status": "Leave"},
    {"date": "18 Jul 2026", "status": "Present"},
]


@app.route("/")
def home():
    if "user" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == USERNAME and password == PASSWORD:
            session["user"] = username
            return redirect(url_for("dashboard"))

        return render_template("login.html", error="Invalid username or password")

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        username=session["user"],
        attendance=attendance_data
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)