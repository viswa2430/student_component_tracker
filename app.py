from flask import Flask, redirect, url_for
from routes.student_routes import student_bp
from routes.faculty_routes import faculty_bp
from routes.admin_routes import admin_bp
from routes.auth_routes import auth_bp
import pymysql

# Flask app
app = Flask(__name__)
app.secret_key = 'your_secret_key'

# MySQL config
MYSQL_HOST = 'localhost'
MYSQL_USER = 'root'
MYSQL_PASSWORD = 'Viswa@240530'
MYSQL_DB = 'project_tracker'

# Function to get MySQL connection (Windows-friendly)


def get_db_connection():
    conn = pymysql.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DB,
        cursorclass=pymysql.cursors.DictCursor
    )
    return conn


# Attach function to app
app.get_db_connection = get_db_connection

# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(faculty_bp)
app.register_blueprint(student_bp)


@app.route('/')
def home():
    # Redirect to login page
    return redirect(url_for('auth.login'))


if __name__ == '__main__':
    app.run(debug=True)
