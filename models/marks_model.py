import mysql.connector
from flask import current_app


def get_db_connection():
    return mysql.connector.connect(
        host=current_app.config.get('MYSQL_HOST'),
        user=current_app.config.get('MYSQL_USER'),
        password=current_app.config.get('MYSQL_PASSWORD'),
        database=current_app.config.get('MYSQL_DB')
    )


def get_all_student_marks():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    # Added CASE statement to handle Eligibility logic automatically
    query = """
        SELECT st.d_no, st.name, 
               m.jostel, m.test, m.assignment, m.library_assignment,
               m.mid_sem, m.end_sem,
               (IFNULL(m.jostel,0) + IFNULL(m.test,0) + IFNULL(m.assignment,0) + 
                IFNULL(m.library_assignment,0) + IFNULL(m.mid_sem,0) + IFNULL(m.end_sem,0)) as total_cia,
               CASE 
                WHEN (IFNULL(m.jostel,0) + IFNULL(m.test,0) + IFNULL(m.assignment,0) + 
                      IFNULL(m.library_assignment,0) + IFNULL(m.mid_sem,0) + IFNULL(m.end_sem,0)) >= 40 
                THEN 'Eligible' 
                ELSE 'Not Eligible' 
               END as status
        FROM students st
        LEFT JOIN marks m ON st.d_no = m.d_no
    """
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return results


def update_marks(d_no, data):
    conn = get_db_connection()
    cursor = conn.cursor()
    # Ensure keys match what comes from your Faculty Form
    query = """
        INSERT INTO marks (d_no, jostel, test, assignment, library_assignment, mid_sem, end_sem)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            jostel=%s, test=%s, assignment=%s, library_assignment=%s, mid_sem=%s, end_sem=%s
    """
    # Using .get(key, 0) prevents the app from crashing if a field is left empty
    params = (
        d_no,
        data.get('jostel', 0), data.get('test', 0), data.get('assignment', 0),
        data.get('library_assignment', 0), data.get(
            'mid_sem', 0), data.get('end_sem', 0),
        data.get('jostel', 0), data.get('test', 0), data.get('assignment', 0),
        data.get('library_assignment', 0), data.get(
            'mid_sem', 0), data.get('end_sem', 0)
    )
    cursor.execute(query, params)
    conn.commit()
    cursor.close()
    conn.close()


def get_marks(d_no):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    # Enhanced for student view to include the calculated total and eligibility
    query = """
        SELECT *, 
        (jostel + test + assignment + library_assignment + mid_sem + end_sem) as total_cia
        FROM marks WHERE d_no = %s
    """
    cursor.execute(query, (d_no,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result
