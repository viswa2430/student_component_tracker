from flask import current_app


def fetch_all(query, args=None):
    conn = current_app.get_db_connection()  # get PyMySQL connection
    with conn.cursor() as cursor:
        cursor.execute(query, args or ())
        result = cursor.fetchall()
    conn.close()
    return result


def fetch_one(query, args=None):
    conn = current_app.get_db_connection()
    with conn.cursor() as cursor:
        cursor.execute(query, args or ())
        result = cursor.fetchone()
    conn.close()
    return result


def execute(query, args=None):
    conn = current_app.get_db_connection()
    with conn.cursor() as cursor:
        cursor.execute(query, args or ())
        conn.commit()
    conn.close()
