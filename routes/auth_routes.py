from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.user_model import student_login, faculty_login, admin_login

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        role = request.form.get("role")
        username = request.form.get("username")
        password = request.form.get("password")

        user_data = None
        target_route = ""
        temp_user_id = None  # Temporary holder

        # 1. Verify credentials and capture the correct ID field
        if role == "student":
            user_data = student_login(username, password)
            if user_data:
                temp_user_id = user_data["d_no"]
                target_route = "student.student_dashboard"

        elif role == "faculty":
            user_data = faculty_login(username, password)
            if user_data:
                temp_user_id = user_data["faculty_id"]
                target_route = "faculty.faculty_dashboard"

        elif role == "admin":
            user_data = admin_login(username, password)
            if user_data:
                temp_user_id = user_data["username"]
                target_route = "admin.admin_dashboard"

        # 2. Process Successful Login
        if user_data:
            session.clear()  # CLEAR FIRST to remove old session data

            # SET KEYS AFTER CLEARING
            session["user_id"] = temp_user_id
            session["role"] = role
            session["name"] = user_data.get("name", user_data.get("username"))

            flash(f"Welcome {session['name']}!", "success")
            return redirect(url_for(target_route))
        else:
            flash(f"Invalid {role} credentials", "danger")

    return render_template("auth/login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("auth.login"))
