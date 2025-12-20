from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from utils.db import fetch_one

# Specify template folder for this blueprint
auth_bp = Blueprint(
    'auth', __name__, template_folder='templates', url_prefix='')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        role = request.form['role']
        username = request.form['username']
        password = request.form['password']

        if role == 'admin':
            user = fetch_one(
                "SELECT * FROM admin WHERE username=%s AND password=%s",
                (username, password)
            )
            if user:
                session['role'] = 'admin'
                session['admin_id'] = user['admin_id']
                return redirect(url_for('admin.admin_dashboard'))

        elif role == 'faculty':
            user = fetch_one(
                "SELECT * FROM faculty WHERE faculty_id=%s AND password=%s",
                (username, password)
            )
            if user:
                session['role'] = 'faculty'
                session['faculty_id'] = user['faculty_id']
                return redirect(url_for('faculty.faculty_dashboard'))

        elif role == 'student':
            user = fetch_one(
                "SELECT * FROM student WHERE d_no=%s AND password=%s",
                (username, password)
            )
            if user:
                session['role'] = 'student'
                session['d_no'] = user['d_no']
                return redirect(url_for('student.student_dashboard'))

        flash("Invalid login credentials", "danger")

    return render_template('auth/login.html')


@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))
