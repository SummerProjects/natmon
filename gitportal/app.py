from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "gx_secret_key"

repositories = [
    {
        "name":"GX-Remote-Access",
        "description":"Unified Infrastructure Management Platform",
        "visibility":"Private"
    },
    {
        "name":"Attendance-System",
        "description":"Employee Attendance Portal",
        "visibility":"Private"
    }
]

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def do_login():

    username = request.form["username"]
    password = request.form["password"]

    if username == "admin" and password == "admin123":
        session["role"] = "admin"
        return redirect("/dashboard")

    elif username == "employee" and password == "employee123":
        session["role"] = "employee"
        return redirect("/dashboard")

    return "Invalid Credentials"

@app.route("/dashboard")
def dashboard():

    role = session.get("role")

    if role is None:
        return redirect("/")

    return render_template(
        "index.html",
        repositories=repositories,
        role=role
    )

@app.route("/repository")
def repository():
    return render_template("repository.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)