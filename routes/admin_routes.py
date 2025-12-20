from flask import Blueprint, render_template
from utils.decorators import admin_required
from utils.db import fetch_all

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


@admin_bp.route('/dashboard')
@admin_required
def admin_dashboard():
    students = fetch_all("SELECT d_no, name FROM student")
    faculty = fetch_all("SELECT faculty_id, name FROM faculty")

    return render_template(
        'admin/admin_dashboard.html',
        students=students,
        faculty_list=faculty
    )
