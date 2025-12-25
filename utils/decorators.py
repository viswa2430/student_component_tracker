from functools import wraps
from flask import session, redirect, url_for, flash

# ------------------ STUDENT LOGIN REQUIRED ------------------


def student_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        # Check if the user is logged in AND if their role is 'student'
        if session.get("role") != "student":
            flash("Please login as a student to access this page.", "danger")
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return wrapper


# ------------------ FACULTY LOGIN REQUIRED ------------------
def faculty_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        # Check if the user is logged in AND if their role is 'faculty'
        if session.get("role") != "faculty":
            flash("Please login as faculty to access this page.", "danger")
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return wrapper


# ------------------ ADMIN LOGIN REQUIRED ------------------
def admin_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        # Check if the user is logged in AND if their role is 'admin'
        if session.get("role") != "admin":
            flash("Administrator access required.", "danger")
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return wrapper
