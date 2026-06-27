from typing import Dict, List, Set


def calculate_match(
    resume_skills: List[str],
    job_skills: List[str]
) -> Dict:
    """
    Compare resume skills with job description skills and
    calculate compatibility score.
    """

    resume_set: Set[str] = set(
        skill.lower().strip()
        for skill in resume_skills
    )

    job_set: Set[str] = set(
        skill.lower().strip()
        for skill in job_skills
    )

    # If no skills were found in the job description,
    # return a neutral result.
    if len(job_set) == 0:
        return {
            "score": 0,
            "matched_skills": [],
            "missing_skills": [],
            "extra_skills": sorted(list(resume_set)),
            "total_required": 0,
            "matched_count": 0,
            "missing_count": 0,
        }

    matched_skills = sorted(
        list(resume_set.intersection(job_set))
    )

    missing_skills = sorted(
        list(job_set.difference(resume_set))
    )

    extra_skills = sorted(
        list(resume_set.difference(job_set))
    )

    score = round(
        (len(matched_skills) / len(job_set)) * 100,
        2,
    )

    # Ensure score remains within 0-100
    score = max(0, min(score, 100))

    return {
        "score": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "extra_skills": extra_skills,
        "total_required": len(job_set),
        "matched_count": len(matched_skills),
        "missing_count": len(missing_skills),
    }


def grade_candidate(score: float) -> str:
    """
    Convert compatibility score into a hiring recommendation.
    """

    if score >= 90:
        return "Excellent Match"

    if score >= 75:
        return "Strong Match"

    if score >= 60:
        return "Good Match"

    if score >= 40:
        return "Average Match"

    return "Needs Improvement"