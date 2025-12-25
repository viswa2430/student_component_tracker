from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from utils.db import get_db
from utils.decorators import admin_required

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/dashboard")
@admin_required
def admin_dashboard():
    db = get_db()
    cur = db.cursor(dictionary=True)
    try:
        # Get Students
        cur.execute("SELECT * FROM students ORDER BY d_no DESC")
        all_students = cur.fetchall()

        # Get Faculty with current load count (No 5-student limit)
        query = """
            SELECT f.faculty_id, f.name, COUNT(s.d_no) as student_count
            FROM faculty f
            LEFT JOIN students s ON f.faculty_id = s.faculty_id
            GROUP BY f.faculty_id
        """
        cur.execute(query)
        all_faculty = cur.fetchall()

        return render_template(
            "admin/admin_dashboard.html",
            students=all_students,
            faculty_list=all_faculty
        )
    finally:
        cur.close()


@admin_bp.route("/students")
@admin_required
def manage_students():
    # Look for 'faculty_id' in the URL (e.g., /admin/students?faculty_id=f01)
    filter_fid = request.args.get('faculty_id')

    db = get_db()
    cur = db.cursor(dictionary=True)
    try:
        if filter_fid:
            # Filtered Query: Only show students for the selected faculty
            query = """
                SELECT s.*, f.name AS faculty_name 
                FROM students s 
                LEFT JOIN faculty f ON s.faculty_id = f.faculty_id 
                WHERE s.faculty_id = %s
            """
            cur.execute(query, (filter_fid,))
        else:
            # Default Query: Show all students
            query = """
                SELECT s.*, f.name AS faculty_name 
                FROM students s 
                LEFT JOIN faculty f ON s.faculty_id = f.faculty_id
            """
            cur.execute(query)

        student_data = cur.fetchall()

        # We still need the full faculty list for the "Add Student" Modal dropdown
        cur.execute("SELECT faculty_id, name FROM faculty")
        fac_list = cur.fetchall()

        return render_template("admin/manage_students.html",
                               students=student_data,
                               faculty_list=fac_list)
    finally:
        cur.close()


@admin_bp.route("/add_student", methods=["POST"])
@admin_required
def add_student():
    d_no = request.form.get("d_no")
    name = request.form.get("name")
    password = request.form.get("password")
    faculty_id = request.form.get("faculty_id")

    db = get_db()
    cur = db.cursor()
    try:
        cur.execute("INSERT INTO students (d_no, name, password, faculty_id) VALUES (%s,%s,%s,%s)",
                    (d_no, name, password, faculty_id))
        cur.execute("INSERT INTO marks (d_no) VALUES (%s)", (d_no,))
        db.commit()
        flash(f"Student {name} added successfully!", "success")
    except Exception as e:
        db.rollback()
        flash(f"Error: {str(e)}", "danger")
    finally:
        cur.close()
    return redirect(url_for("admin.manage_students"))


@admin_bp.route("/delete_student/<d_no>")
@admin_required
def delete_student(d_no):
    db = get_db()
    cur = db.cursor()
    try:
        # Cascade delete manually if DB foreign keys aren't set to CASCADE
        cur.execute("DELETE FROM feedback WHERE d_no=%s", (d_no,))
        cur.execute("DELETE FROM submissions WHERE d_no=%s", (d_no,))
        cur.execute("DELETE FROM marks WHERE d_no=%s", (d_no,))
        cur.execute("DELETE FROM students WHERE d_no=%s", (d_no,))
        db.commit()
        flash("Student record and associated data deleted.", "warning")
    except Exception as e:
        db.rollback()
        flash(f"Delete failed: {str(e)}", "danger")
    finally:
        cur.close()
    return redirect(url_for("admin.manage_students"))


@admin_bp.route("/faculty")
@admin_required
def manage_faculty():
    db = get_db()
    cur = db.cursor(dictionary=True)
    try:
        # Get faculty and their student counts for the table
        query = """
            SELECT f.*, COUNT(s.d_no) as student_count 
            FROM faculty f 
            LEFT JOIN students s ON f.faculty_id = s.faculty_id 
            GROUP BY f.faculty_id
        """
        cur.execute(query)
        faculty_data = cur.fetchall()
        return render_template("admin/manage_faculty.html", faculty=faculty_data)
    finally:
        cur.close()


@admin_bp.route("/add_faculty", methods=["POST"])
@admin_required
def add_faculty():
    fid = request.form.get("faculty_id")
    name = request.form.get("name")
    password = request.form.get("password")

    db = get_db()
    cur = db.cursor()
    try:
        cur.execute("INSERT INTO faculty (faculty_id, name, password) VALUES (%s,%s,%s)",
                    (fid, name, password))
        db.commit()
        flash("Faculty member added successfully.", "success")
    except Exception as e:
        db.rollback()
        flash(f"Error: {str(e)}", "danger")
    finally:
        cur.close()
    return redirect(url_for("admin.manage_faculty"))


@admin_bp.route("/delete_faculty/<fid>")
@admin_required
def delete_faculty(fid):
    db = get_db()
    cur = db.cursor()
    try:
        # Set faculty_id to NULL for students assigned to this faculty instead of blocking delete
        cur.execute(
            "UPDATE students SET faculty_id = NULL WHERE faculty_id = %s", (fid,))
        cur.execute("DELETE FROM faculty WHERE faculty_id = %s", (fid,))
        db.commit()
        flash("Faculty removed. Assigned students are now unassigned.", "warning")
    except Exception as e:
        db.rollback()
        flash(f"Error: {str(e)}", "danger")
    finally:
        cur.close()
    return redirect(url_for("admin.manage_faculty"))
