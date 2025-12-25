from utils.db import get_db


def test_connection():
    try:
        db = get_db()
        print("Database connection successful")
        db.close()
    except Exception as e:
        print("Database connection failed")
        print(e)


if __name__ == "__main__":
    test_connection()
