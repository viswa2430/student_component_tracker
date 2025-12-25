from utils.db import get_db


def give_feedback(d_no, feedback, assignment_marks):
    db = get_db()
    cur = db.cursor()
    try:
        # 1. Update/Insert into feedback table
        cur.execute("""
            INSERT INTO feedback (d_no, feedback, assignment_marks)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE
            feedback=%s,
            assignment_marks=%s
        """, (d_no, feedback, assignment_marks, feedback, assignment_marks))

        # 2. Sync with marks table (using INSERT...ON DUPLICATE to handle new records)
        cur.execute("""
            INSERT INTO marks (d_no, assignment)
            VALUES (%s, %s)
            ON DUPLICATE KEY UPDATE
            assignment=%s
        """, (d_no, assignment_marks, assignment_marks))

        db.commit()
    except Exception as e:
        db.rollback()
        print(f"Feedback Error: {e}")
        raise e
    finally:
        cur.close()


def get_feedback(d_no):
    db = get_db()
    cur = db.cursor(dictionary=True)
    try:
        cur.execute(
            "SELECT * FROM feedback WHERE d_no=%s",
            (d_no,)
        )
        return cur.fetchone()
    finally:
        cur.close()
