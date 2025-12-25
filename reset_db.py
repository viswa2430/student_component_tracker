import mysql.connector
from config import Config


def reset_database():
    db = mysql.connector.connect(
        host=Config.DB_HOST,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD
    )
    cur = db.cursor()

    cur.execute("DROP DATABASE IF EXISTS student_component_tracker")
    cur.execute("CREATE DATABASE student_component_tracker")

    print("Database reset successfully.")


if __name__ == "__main__":
    reset_database()
