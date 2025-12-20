from flask import Blueprint, render_template, request, redirect, url_for, flash
from utils.decorators import faculty_required
from utils.db import fetch_all, execute

faculty_bp = Blueprint('faculty', __name__, url_prefix='/faculty')


@faculty_bp.route('/dashboard')
@faculty_required
def faculty_dashboard():
    projects = fetch_all("""
    SELECT p.project_id, p.title, p.description, p.submission_datetime,
           p.mark, p.file_name, s.d_no, s.name
    FROM project p
    JOIN student s ON p.student_d_no = s.d_no
""")

    return render_template('faculty/faculty_dashboard.html', projects=projects)


@faculty_bp.route('/assign_mark/<int:project_id>', methods=['POST'])
@faculty_required
def assign_mark(project_id):
    mark = request.form['mark']

    execute(
        "UPDATE project SET mark=%s WHERE project_id=%s",
        (mark, project_id)
    )

    flash("Mark updated successfully", "success")
    return redirect(url_for('faculty.faculty_dashboard'))
