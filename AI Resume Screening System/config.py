import os


class Config:
    # Flask
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "change-this-to-a-long-random-secret-key"
    )

    # SQLite Database
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))

    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" +
        os.path.join(BASE_DIR, "database", "database.db")
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # File Upload
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
    REPORT_FOLDER = os.path.join(BASE_DIR, "reports")

    MAX_CONTENT_LENGTH = 10 * 1024 * 1024  # 10 MB

    ALLOWED_EXTENSIONS = {
        "pdf",
        "docx",
    }

    # Resume Matching
    MIN_SCORE = 0
    MAX_SCORE = 100

    # PDF Report
    REPORT_TITLE = "AI Resume Screening Report"

    # Application
    APP_NAME = "AI Resume Screening System"
    APP_VERSION = "1.0.0"

    # Skill Detection
    SKILL_MATCH_CASE_SENSITIVE = False

    # Upload Security
    SEND_FILE_MAX_AGE_DEFAULT = 0

    # Timezone
    TIMEZONE = "Asia/Kolkata"