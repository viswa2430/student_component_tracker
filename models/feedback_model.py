from utils.db import execute, fetch_all


class FeedbackModel:

    @staticmethod
    def add_feedback(project_id, faculty_id, comments):
        execute(
            "INSERT INTO feedback (project_id, faculty_id, comments) VALUES (%s, %s, %s)",
            (project_id, faculty_id, comments)
        )

    @staticmethod
    def get_feedback_by_project(project_id):
        return fetch_all(
            "SELECT * FROM feedback WHERE project_id=%s",
            (project_id,)
        )
