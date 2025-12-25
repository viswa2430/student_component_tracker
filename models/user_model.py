from utils.db import get_db


def verify_user(table, id_column, user_id, password):
    """Generic helper to verify credentials across different tables."""
    db = get_db()
    cur = db.cursor(dictionary=True)
    try:
        # Use a parameterized query to prevent SQL injection
        query = f"SELECT * FROM {table} WHERE {id_column} = %s AND password = %s"
        cur.execute(query, (user_id, password))
        user = cur.fetchone()
        return user
    finally:
        cur.close()  # Always close the cursor to free up resources


def student_login(d_no, password):
    return verify_user("students", "d_no", d_no, password)


def faculty_login(fid, password):
    return verify_user("faculty", "faculty_id", fid, password)


def admin_login(username, password):
    return verify_user("admin", "username", username, password)
