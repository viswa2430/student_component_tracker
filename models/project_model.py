from utils.db import get_db


def get_all_submissions_by_faculty(faculty_id):
    db = get_db()
    cur = db.cursor(dictionary=True)
    try:
        # Fetches title along with file info
        query = """
            SELECT 
                s.d_no, 
                s.name, 
                sub.title,
                sub.file_path, 
                sub.submitted_on
            FROM students s
            LEFT JOIN submissions sub ON s.d_no = sub.d_no
            WHERE s.faculty_id = %s
        """
        cur.execute(query, (faculty_id,))
        return cur.fetchall()
    finally:
        cur.close()
