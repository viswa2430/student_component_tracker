import mysql.connector
from config import Config


def get_db():
    """Return a new database connection"""
    return mysql.connector.connect(
        host=Config.DB_HOST,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        database=Config.DB_NAME
    )


def fetch_all(query, params=None):
    """Fetch all rows from a SELECT query as dictionaries"""
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(query, params or ())
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return results


def fetch_one(query, params=None):
    """Fetch a single row from a SELECT query as a dictionary"""
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(query, params or ())
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result


def execute(query, params=None):
    """Execute an INSERT, UPDATE, or DELETE query"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(query, params or ())
    conn.commit()
    cursor.close()
    conn.close()
