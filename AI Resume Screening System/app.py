import os

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    send_file,
)

from werkzeug.utils import secure_filename

from config import Config
from database.models import db, Resume

from services.resume_parser import extract_resume_text
from services.skill_extractor import extract_skills
from services.matcher import calculate_match
from services.ai_engine import generate_suggestions
from services.report_generator import generate_pdf_report


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    with app.app_context():
        db.create_all()

    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(app.config["REPORT_FOLDER"], exist_ok=True)

    register_routes(app)

    return app


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in Config.ALLOWED_EXTENSIONS
    )


def register_routes(app):
    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/dashboard")
    def dashboard():
        resumes = Resume.query.order_by(Resume.created_at.desc()).all()
        return render_template(
            "dashboard.html",
            resumes=resumes,
        )

    @app.route("/analyze", methods=["POST"])
    def analyze():
        if "resume" not in request.files:
            flash("Please upload a resume.", "danger")
            return redirect(url_for("index"))

        resume_file = request.files["resume"]
        job_description = request.form.get("job_description", "").strip()

        if resume_file.filename == "":
            flash("No file selected.", "danger")
            return redirect(url_for("index"))

        if not allowed_file(resume_file.filename):
            flash("Only PDF and DOCX files are allowed.", "danger")
            return redirect(url_for("index"))

        filename = secure_filename(resume_file.filename)

        upload_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            filename,
        )

        resume_file.save(upload_path)

        resume_text = extract_resume_text(upload_path)

        resume_skills = extract_skills(resume_text)

        jd_skills = extract_skills(job_description)

        result = calculate_match(
            resume_skills,
            jd_skills,
        )

        suggestions = generate_suggestions(
            result["missing_skills"],
            result["score"],
        )

        resume = Resume(
            filename=filename,
            score=result["score"],
            matched_skills=", ".join(result["matched_skills"]),
            missing_skills=", ".join(result["missing_skills"]),
            suggestions=suggestions,
        )

        db.session.add(resume)
        db.session.commit()

        return render_template(
            "report.html",
            filename=filename,
            score=result["score"],
            matched=result["matched_skills"],
            missing=result["missing_skills"],
            suggestions=suggestions,
            resume_id=resume.id,
        )

    @app.route("/download/<int:resume_id>")
    def download_report(resume_id):
        resume = Resume.query.get_or_404(resume_id)

        report_path = generate_pdf_report(resume)

        return send_file(
            report_path,
            as_attachment=True,
        )

    @app.errorhandler(404)
    def not_found(error):
        return (
            render_template("error.html"),
            404,
        )


app = create_app()

if __name__ == "__main__":
    app.run(
        debug=True,
    )