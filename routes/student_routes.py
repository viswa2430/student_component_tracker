from flask import Blueprint, render_template, request, redirect, url_for, flash, session, current_app
from utils.decorators import student_required
from utils.db import fetch_all
from utils.helpers import save_uploaded_file
from models.project_model import ProjectModel
import os

student_bp = Blueprint('student', __name__, url_prefix='/student')


@student_bp.route('/dashboard')
@student_required
def student_dashboard():
    projects = fetch_all(
        "SELECT * FROM project WHERE student_d_no=%s",
        (session['d_no'],)
    )
    return render_template('student/student_dashboard.html', projects=projects)


@student_bp.route('/submit_project', methods=['GET', 'POST'])
@student_required
def submit_project():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        file = request.files.get('project_file')

        if not file:
            flash("Please upload a project file", "danger")
            return redirect(url_for('student.submit_project'))

        upload_folder = os.path.join(
            current_app.root_path,
            'static', 'uploads', 'student_projects'
        )

        file_name = save_uploaded_file(file, upload_folder)

        if not file_name:
            flash("Invalid file type! Upload PDF / DOC / ZIP only.", "danger")
            return redirect(url_for('student.submit_project'))

        # Save project using MODEL (MVC correct)
        ProjectModel.submit_project(
            session['d_no'],
            title,
            description,
            file_name
        )

        flash("Project submitted successfully!", "success")
        return redirect(url_for('student.student_dashboard'))

    return render_template('student/submit_project.html')
