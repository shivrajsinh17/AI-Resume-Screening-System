import os
import uuid
from datetime import datetime
from werkzeug.utils import secure_filename


def generate_unique_filename(filename: str) -> str:
    """
    Generate a unique filename while preserving the original extension.

    Example:
        resume.pdf
        ->
        20260627_143501_a1b2c3d4_resume.pdf
    """
    filename = secure_filename(filename)

    name, extension = os.path.splitext(filename)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    unique_id = uuid.uuid4().hex[:8]

    return f"{timestamp}_{unique_id}_{name}{extension}"


def ensure_directory(path: str) -> None:
    """
    Create a directory if it does not already exist.
    """
    os.makedirs(path, exist_ok=True)


def format_percentage(score: float) -> str:
    """
    Format a compatibility score for display.
    """
    return f"{round(score, 2)}%"


def score_color(score: float) -> str:
    """
    Return a Bootstrap color class based on score.
    """

    if score >= 85:
        return "success"

    if score >= 70:
        return "primary"

    if score >= 55:
        return "warning"

    return "danger"


def split_skills(skill_string: str):
    """
    Convert comma-separated skills into a list.
    """

    if not skill_string:
        return []

    return [
        skill.strip()
        for skill in skill_string.split(",")
        if skill.strip()
    ]


def join_skills(skill_list):
    """
    Convert a list of skills into a comma-separated string.
    """

    if not skill_list:
        return ""

    return ", ".join(sorted(set(skill_list)))


def current_timestamp() -> str:
    """
    Return the current timestamp as a formatted string.
    """
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


def truncate_text(text: str, length: int = 150) -> str:
    """
    Truncate long text for UI previews.
    """

    if not text:
        return ""

    if len(text) <= length:
        return text

    return text[:length].rstrip() + "..."