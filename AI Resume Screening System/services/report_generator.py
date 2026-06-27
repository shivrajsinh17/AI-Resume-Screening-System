import os
from datetime import datetime

from flask import current_app
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


def _safe_text(value):
    """
    Convert None values to empty strings.
    """
    if value is None:
        return ""
    return str(value)


def generate_pdf_report(resume):
    """
    Generate a professional PDF report for a screened resume.

    Returns:
        str: Absolute path to the generated PDF.
    """

    report_directory = current_app.config["REPORT_FOLDER"]
    os.makedirs(report_directory, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    pdf_filename = (
        f"Resume_Report_{resume.id}_{timestamp}.pdf"
    )

    pdf_path = os.path.join(
        report_directory,
        pdf_filename,
    )

    document = SimpleDocTemplate(
        pdf_path,
        rightMargin=0.6 * inch,
        leftMargin=0.6 * inch,
        topMargin=0.6 * inch,
        bottomMargin=0.6 * inch,
    )

    styles = getSampleStyleSheet()

    title_style = styles["Heading1"]
    title_style.alignment = TA_CENTER
    title_style.textColor = colors.HexColor("#0F62FE")

    heading_style = styles["Heading2"]
    heading_style.textColor = colors.HexColor("#0F62FE")

    normal_style = styles["BodyText"]

    story = []

    # --------------------------------------------------
    # Title
    # --------------------------------------------------

    story.append(
        Paragraph(
            "AI Resume Screening Report",
            title_style,
        )
    )

    story.append(Spacer(1, 0.30 * inch))

    # --------------------------------------------------
    # Summary Table
    # --------------------------------------------------

    table_data = [
        ["Candidate Resume", _safe_text(resume.filename)],
        ["Compatibility Score", f"{resume.score}%"],
        [
            "Generated On",
            datetime.now().strftime("%d %B %Y %I:%M %p"),
        ],
    ]

    table = Table(
        table_data,
        colWidths=[2.3 * inch, 4.0 * inch],
    )

    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#0F62FE")),
                ("TEXTCOLOR", (0, 0), (0, -1), colors.white),
                ("BACKGROUND", (1, 0), (1, -1), colors.whitesmoke),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ]
        )
    )

    story.append(table)

    story.append(Spacer(1, 0.35 * inch))

    # --------------------------------------------------
    # Matched Skills
    # --------------------------------------------------

    story.append(
        Paragraph(
            "Matched Skills",
            heading_style,
        )
    )

    matched = _safe_text(resume.matched_skills)

    if matched.strip():
        for skill in matched.split(","):
            story.append(
                Paragraph(
                    f"• {skill.strip()}",
                    normal_style,
                )
            )
    else:
        story.append(
            Paragraph(
                "No matched skills detected.",
                normal_style,
            )
        )

    story.append(Spacer(1, 0.25 * inch))

    # --------------------------------------------------
    # Missing Skills
    # --------------------------------------------------

    story.append(
        Paragraph(
            "Missing Skills",
            heading_style,
        )
    )

    missing = _safe_text(resume.missing_skills)

    if missing.strip():
        for skill in missing.split(","):
            story.append(
                Paragraph(
                    f"• {skill.strip()}",
                    normal_style,
                )
            )
    else:
        story.append(
            Paragraph(
                "No missing skills.",
                normal_style,
            )
        )

    story.append(Spacer(1, 0.25 * inch))

    # --------------------------------------------------
    # AI Suggestions
    # --------------------------------------------------

    story.append(
        Paragraph(
            "AI Suggestions",
            heading_style,
        )
    )

    suggestion_text = _safe_text(
        resume.suggestions
    ).replace("\n", "<br/>")

    story.append(
        Paragraph(
            suggestion_text,
            normal_style,
        )
    )

    story.append(Spacer(1, 0.30 * inch))

    # --------------------------------------------------
    # Footer
    # --------------------------------------------------

    footer = (
        "<b>Generated by AI Resume Screening System</b><br/>"
        "This report is intended to help evaluate resume compatibility "
        "with the provided job description."
    )

    story.append(
        Paragraph(
            footer,
            normal_style,
        )
    )

    document.build(story)

    return pdf_path