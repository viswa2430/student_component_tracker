import os


class Config:
    SECRET_KEY = "secret123"

    # Database
    MYSQL_HOST = "localhost"
    MYSQL_USER = "root"
    MYSQL_PASSWORD = "Viswa@240530"
    MYSQL_DB = "student_component_tracker"

    DB_HOST = MYSQL_HOST
    DB_USER = MYSQL_USER
    DB_PASSWORD = MYSQL_PASSWORD
    DB_NAME = MYSQL_DB

    # File Upload Settings
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB

    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    UPLOAD_FOLDER = os.path.join(
        BASE_DIR, "static", "uploads", "student_projects")
