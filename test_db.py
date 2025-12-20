from app import app

with app.app_context():
    try:
        conn = app.get_db_connection()  # use the function, NOT app.mysql
        cur = conn.cursor()
        cur.execute("SELECT NOW()")
        print("✅ Database connected successfully")
        conn.close()
    except Exception as e:
        print("❌ Database error")
        print(e)
