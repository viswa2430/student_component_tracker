from flask import Blueprint, render_template, request, redirect, url_for, session, flash, send_from_directory, current_app
from utils.db import get_db
from models.marks_model import update_marks
from models.project_model import get_all_submissions_by_faculty
from utils.decorators import faculty_required
import os

faculty_bp = Blueprint("faculty", __name__, url_prefix="/faculty")


@faculty_bp.route("/dashboard")
@faculty_required
def faculty_dashboard():
    faculty_id = session.get("user_id")
    submissions = get_all_submissions_by_faculty(faculty_id)
    return render_template("faculty/faculty_dashboard.html", submissions=submissions)


@faculty_bp.route("/download/<filename>")
@faculty_required
def download_project(filename):
    upload_folder = current_app.config["UPLOAD_FOLDER"]
    return send_from_directory(upload_folder, filename, as_attachment=True)


@faculty_bp.route("/manage_marks")
@faculty_required
def manage_marks():
    faculty_id = session.get("user_id")
    db = get_db()
    cur = db.cursor(dictionary=True)
    try:
        query = """
            SELECT s.name, s.d_no, s.faculty_id, m.*,
            (m.jostel + m.test + m.assignment + m.library_assignment + m.mid_sem + m.end_sem) AS total_cia
            FROM students s
            JOIN marks m ON s.d_no = m.d_no
            WHERE s.faculty_id = %s
        """
        cur.execute(query, (faculty_id,))
        students = cur.fetchall()
        return render_template("faculty/manage_marks.html", students_marks=students)
    finally:
        cur.close()


@faculty_bp.route("/update_marks", methods=["POST"])
@faculty_required
def update():
    try:
        d_no = request.form.get("student_d_no")
        if not d_no:
            flash("Please select a student", "warning")
            return redirect(url_for("faculty.manage_marks"))

        data = {
            "jostel": int(request.form.get("jostel_marks", 0)),
            "test": int(request.form.get("test_marks", 0)),
            "assignment": int(request.form.get("assignment_marks", 0)),
            "library_assignment": int(request.form.get("library_assignment_marks", 0)),
            "mid_sem": int(request.form.get("mid_sem_marks", 0)),
            "end_sem": int(request.form.get("end_sem_marks", 0))
        }

        update_marks(d_no, data)
        flash("Marks updated successfully", "success")
    except Exception as e:
        flash(f"Error updating marks: {str(e)}", "danger")

    return redirect(url_for("faculty.manage_marks"))
