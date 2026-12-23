from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = []

@app.route("/")
def home():
    return render_template("index.html", students=students)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/add-student", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        course = request.form.get("course")

        students.append({
            "name": name,
            "email": email,
            "course": course
        })

        return redirect(url_for("home"))

    return render_template("add_student.html")

@app.route("/courses")
def courses():
    return render_template("courses.html")

if __name__ == "__main__":
    app.run(debug=True)