from utils.db import fetch_all


class SubmissionModel:

    @staticmethod
    def get_all_submissions():
        return fetch_all("""
            SELECT s.d_no, s.name, p.title, p.submission_datetime, p.mark
            FROM project p
            JOIN student s ON p.student_d_no = s.d_no
        """)
