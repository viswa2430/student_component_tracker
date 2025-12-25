from flask import Blueprint, render_template, session, redirect, url_for, request, flash, current_app
from models.marks_model import get_marks
from models.submission_model import submit_assignment, get_student_submission
from utils.decorators import student_required
from utils.db import get_db
from werkzeug.utils import secure_filename
import os

student_bp = Blueprint("student", __name__, url_prefix="/student")


@student_bp.route("/dashboard")
@student_required
def student_dashboard():
    d_no = session.get("user_id")
    db = get_db()
    cur = db.cursor(dictionary=True)

    try:
        cur.execute("""
            SELECT *,
            (jostel + test + assignment + library_assignment + mid_sem + end_sem) AS total_cia
            FROM marks WHERE d_no = %s
        """, (d_no,))
        marks = cur.fetchone()

        submission = get_student_submission(d_no)

        return render_template(
            "student/student_dashboard.html",
            marks=marks,
            submission=submission
        )
    finally:
        cur.close()


@student_bp.route("/submit", methods=["GET", "POST"])
@student_required
def submit_project():
    if request.method == "POST":
        d_no = session.get("user_id")

        # ✅ Check file exists
        if "project_file" not in request.files:
            flash("No file part found", "danger")
            return redirect(request.url)

        file = request.files["project_file"]

        if not file or file.filename == "":
            flash("Please select a file", "danger")
            return redirect(request.url)

        # Form fields
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()

        # ✅ Safe filename
        original_name = secure_filename(file.filename)
        filename = f"{d_no}_{original_name}"

        # ✅ Absolute upload directory (SAFE)
        upload_folder = os.path.join(
            current_app.root_path,
            "static",
            "uploads",
            "student_projects"
        )

        # ✅ Always create folder safely
        try:
            os.makedirs(upload_folder, exist_ok=True)
        except Exception as e:
            flash(f"Folder creation failed: {str(e)}", "danger")
            return redirect(request.url)

        file_path = os.path.join(upload_folder, filename)

        try:
            # ✅ Save file
            file.save(file_path)

            # ✅ Save record to DB
            submit_assignment(d_no, filename, title, description)

            flash("Project submitted successfully!", "success")
            return redirect(url_for("student.student_dashboard"))

        except Exception as e:
            flash(f"Upload Error: {str(e)}", "danger")
            return redirect(request.url)

    return render_template("student/submit_project.html")
