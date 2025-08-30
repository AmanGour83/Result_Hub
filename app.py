# app.py
from flask import Flask, render_template, request, redirect, url_for, flash
from student_tracker import StudentTracker

app = Flask(__name__)
app.secret_key = "replace_this_with_a_random_secret_in_prod"

tracker = StudentTracker()

@app.route("/")
def index():
    students = tracker.get_all_students()
    return render_template("index.html", students=students)

@app.route("/add_student", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        roll = request.form.get("roll")
        name = request.form.get("name", "").strip()
        if not roll or not name:
            flash("Please provide both roll number and name.", "danger")
            return redirect(url_for("add_student"))
        try:
            ok, msg = tracker.add_student(int(roll), name)
        except ValueError:
            ok, msg = False, "Roll must be an integer."
        flash(msg, "success" if ok else "danger")
        if ok:
            return redirect(url_for("index"))
    return render_template("add_student.html")

@app.route("/add_grade", methods=["GET", "POST"])
def add_grade():
    students = tracker.get_all_students()
    if request.method == "POST":
        roll = request.form.get("roll")
        subject = request.form.get("subject", "").strip()
        grade = request.form.get("grade")
        if not roll or not subject or grade is None:
            flash("Fill all fields.", "danger")
            return redirect(url_for("add_grade"))
        try:
            ok, msg = tracker.add_grade(int(roll), subject, int(grade))
        except ValueError:
            ok, msg = False, "Roll and grade must be integers."
        flash(msg, "success" if ok else "danger")
        if ok:
            return redirect(url_for("view_student", roll=roll))
    return render_template("add_grade.html", students=students)

@app.route("/student/<int:roll>")
def view_student(roll):
    student = tracker.get_student(roll)
    if not student:
        flash(f"Student with roll {roll} not found.", "danger")
        return redirect(url_for("index"))
    return render_template("view_student.html", student=student)

@app.route("/class_report")
def class_report():
    report = tracker.class_report()
    subjects = set()
    for r in report:
        subjects.update(r.get("grades", {}).keys())
    subjects = sorted(list(subjects))
    return render_template("class_report.html", report=report, subjects=subjects)

@app.route("/topper")
def topper():
    subject = request.args.get("subject")
    if not subject:
        flash("No subject specified.", "danger")
        return redirect(url_for("class_report"))
    top = tracker.subject_topper(subject)
    if not top:
        flash(f"No grades recorded for subject: {subject}", "warning")
        return redirect(url_for("class_report"))
    return render_template("topper.html", top=top, subject=subject)

@app.route("/backup")
def backup():
    # Export all students and grades as simple CSV text to download (basic)
    import csv
    from io import StringIO
    si = StringIO()
    writer = csv.writer(si)
    writer.writerow(["roll", "name", "subject", "grade"])
    report = tracker.class_report()
    for s in report:
        roll = s["roll"]
        name = s["name"]
        if s["grades"]:
            for subj, grd in s["grades"].items():
                writer.writerow([roll, name, subj, grd])
        else:
            writer.writerow([roll, name, "", ""])
    output = si.getvalue()
    return app.response_class(output, mimetype="text/csv", headers={"Content-Disposition":"attachment;filename=students_backup.csv"})

if __name__ == "__main__":
    app.run(debug=True)
