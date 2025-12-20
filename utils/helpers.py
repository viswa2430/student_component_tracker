import os
from werkzeug.utils import secure_filename


def allowed_file(filename):
    """
    Check whether the uploaded file has an allowed extension
    """
    ALLOWED_EXTENSIONS = {"pdf", "doc", "docx", "zip"}
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def save_uploaded_file(file, upload_folder):
    """
    Save uploaded file securely to the given folder
    """
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file_path = os.path.join(upload_folder, filename)
        file.save(file_path)
        return filename
    return None
