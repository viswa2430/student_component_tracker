from utils.db import get_db
from datetime import datetime


def submit_assignment(d_no, filename, title, description):
    db = get_db()
    cur = db.cursor()
    try:
        query = """
            INSERT INTO submissions (d_no, file_path, title, description, submitted_on)
            VALUES (%s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE 
                file_path = VALUES(file_path),
                title = VALUES(title),
                description = VALUES(description),
                submitted_on = VALUES(submitted_on)
        """
        cur.execute(query, (d_no, filename, title,
                    description, datetime.now()))
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        cur.close()


def get_student_submission(d_no):
    db = get_db()
    cur = db.cursor(dictionary=True)
    try:
        cur.execute("SELECT * FROM submissions WHERE d_no = %s", (d_no,))
        return cur.fetchone()
    finally:
        cur.close()


def get_all_submissions_by_faculty(faculty_id):
    db = get_db()
    cur = db.cursor(dictionary=True)
    try:
        query = """
            SELECT s.d_no, sub.file_path, sub.title, sub.description, sub.submitted_on
            FROM submissions sub
            JOIN students s ON sub.d_no = s.d_no
            WHERE s.faculty_id = %s
            ORDER BY sub.submitted_on DESC
        """
        cur.execute(query, (faculty_id,))
        return cur.fetchall()
    finally:
        cur.close()
