from utils.db import fetch_all, execute


class ProjectModel:

    @staticmethod
    def get_all_projects():
        return fetch_all("""
            SELECT p.project_id, p.title, p.description, p.file_name,
                   p.submission_datetime, p.mark,
                   s.d_no, s.name
            FROM project p
            JOIN student s ON p.student_d_no = s.d_no
        """)

    @staticmethod
    def get_projects_by_student(d_no):
        return fetch_all(
            "SELECT * FROM project WHERE student_d_no=%s",
            (d_no,)
        )

    @staticmethod
    def submit_project(d_no, title, description, file_name):
        execute(
            """
            INSERT INTO project (student_d_no, title, description, file_name)
            VALUES (%s, %s, %s, %s)
            """,
            (d_no, title, description, file_name)
        )

    @staticmethod
    def assign_mark(project_id, mark):
        execute(
            "UPDATE project SET mark=%s WHERE project_id=%s",
            (mark, project_id)
        )
