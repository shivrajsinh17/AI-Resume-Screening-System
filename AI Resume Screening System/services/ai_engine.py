from typing import List


def generate_suggestions(
    missing_skills: List[str],
    score: float
) -> str:
    """
    Generate intelligent resume improvement suggestions based on
    compatibility score and missing skills.
    """

    suggestions = []

    # Overall evaluation
    if score >= 90:
        suggestions.append(
            "Excellent match. Your resume closely aligns with the job description."
        )
        suggestions.append(
            "Keep your resume updated with your latest projects and certifications."
        )

    elif score >= 75:
        suggestions.append(
            "Strong profile. Adding a few missing technical skills could significantly improve your chances."
        )

    elif score >= 60:
        suggestions.append(
            "Good foundation. Strengthen your resume by highlighting relevant experience and technical skills."
        )

    elif score >= 40:
        suggestions.append(
            "Your resume partially matches the job requirements. Focus on acquiring and showcasing the missing skills."
        )

    else:
        suggestions.append(
            "Your resume has a low compatibility score. Consider updating your skills, projects, and certifications before applying."
        )

    # Missing skills guidance
    if missing_skills:
        suggestions.append("")
        suggestions.append("Recommended skills to learn:")

        for skill in missing_skills:
            suggestions.append(f"• {skill}")

        suggestions.append("")
        suggestions.append(
            "After gaining these skills, update your resume with practical projects that demonstrate them."
        )
    else:
        suggestions.append("")
        suggestions.append(
            "No major technical skill gaps were detected."
        )
        suggestions.append(
            "Focus on improving resume formatting, measurable achievements, and impactful project descriptions."
        )

    # Universal recommendations
    suggestions.extend(
        [
            "",
            "General recommendations:",
            "• Quantify your achievements with numbers and measurable results.",
            "• Include relevant certifications and training.",
            "• Showcase GitHub projects and portfolio links.",
            "• Tailor your resume for each job application.",
            "• Keep your resume concise and ATS-friendly.",
        ]
    )

    return "\n".join(suggestions)