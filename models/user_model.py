from utils.db import fetch_one, fetch_all


class UserModel:

    @staticmethod
    def admin_login(username, password):
        return fetch_one(
            "SELECT * FROM admin WHERE username=%s AND password=%s",
            (username, password)
        )

    @staticmethod
    def faculty_login(faculty_id, password):
        return fetch_one(
            "SELECT * FROM faculty WHERE faculty_id=%s AND password=%s",
            (faculty_id, password)
        )

    @staticmethod
    def student_login(d_no, password):
        return fetch_one(
            "SELECT * FROM student WHERE d_no=%s AND password=%s",
            (d_no, password)
        )

    @staticmethod
    def get_all_students():
        return fetch_all("SELECT d_no, name FROM student")

    @staticmethod
    def get_all_faculty():
        return fetch_all("SELECT faculty_id, name FROM faculty")
