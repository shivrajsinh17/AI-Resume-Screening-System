import pdfplumber
import docx
import re

SKILLS = [
    "python","java","c","c++","html","css","javascript",
    "flask","django","sql","mysql","git","github",
    "machine learning","tensorflow","keras","numpy",
    "pandas","opencv"
]


def read_resume(path):

    text = ""

    if path.endswith(".pdf"):

        with pdfplumber.open(path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:

                    text += page_text

    elif path.endswith(".docx"):

        doc = docx.Document(path)

        for para in doc.paragraphs:

            text += para.text

    return text.lower()


def analyze_resume(path, job_description):

    resume_text = read_resume(path)

    found = []

    for skill in SKILLS:

        if re.search(r"\b"+re.escape(skill)+r"\b", resume_text):

            found.append(skill.title())

    matched = []

    missing = []

    jd = job_description.lower()

    for skill in SKILLS:

        if skill in jd:

            if skill.title() in found:

                matched.append(skill.title())

            else:

                missing.append(skill.title())

    total = len(matched) + len(missing)

    if total == 0:
        score = 0
    else:
        score = round((len(matched) / total) * 100)

    return {
        "score": score,
        "skills": found,
        "matched": matched,
        "missing": missing
    }