from datetime import datetime

from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


class Resume(db.Model):
    __tablename__ = "resumes"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    filename = db.Column(
        db.String(255),
        nullable=False
    )

    score = db.Column(
        db.Float,
        nullable=False,
        default=0.0
    )

    matched_skills = db.Column(
        db.Text,
        nullable=True
    )

    missing_skills = db.Column(
        db.Text,
        nullable=True
    )

    suggestions = db.Column(
        db.Text,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    def to_dict(self):
        return {
            "id": self.id,
            "filename": self.filename,
            "score": self.score,
            "matched_skills": self.matched_skills.split(", ")
            if self.matched_skills
            else [],
            "missing_skills": self.missing_skills.split(", ")
            if self.missing_skills
            else [],
            "suggestions": self.suggestions,
            "created_at": self.created_at.strftime(
                "%d-%m-%Y %H:%M:%S"
            ),
        }

    def __repr__(self):
        return (
            f"<Resume "
            f"id={self.id} "
            f"filename='{self.filename}' "
            f"score={self.score}>"
        )