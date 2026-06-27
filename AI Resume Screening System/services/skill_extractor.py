import re


SKILLS = {
    # Programming Languages
    "python",
    "java",
    "c",
    "c++",
    "c#",
    "javascript",
    "typescript",
    "php",
    "ruby",
    "go",
    "golang",
    "rust",
    "swift",
    "kotlin",
    "scala",
    "r",
    "matlab",
    "perl",
    "dart",

    # Web
    "html",
    "css",
    "bootstrap",
    "tailwind",
    "sass",
    "react",
    "reactjs",
    "vue",
    "vuejs",
    "angular",
    "nextjs",
    "node",
    "nodejs",
    "express",
    "flask",
    "django",
    "fastapi",
    "spring",
    "spring boot",
    "laravel",

    # Database
    "sql",
    "mysql",
    "postgresql",
    "sqlite",
    "mongodb",
    "redis",
    "oracle",
    "firebase",
    "mariadb",

    # AI / ML
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "ai",
    "nlp",
    "computer vision",
    "tensorflow",
    "keras",
    "pytorch",
    "opencv",
    "scikit-learn",
    "pandas",
    "numpy",
    "matplotlib",

    # DevOps / Cloud
    "git",
    "github",
    "gitlab",
    "docker",
    "kubernetes",
    "jenkins",
    "linux",
    "ubuntu",
    "aws",
    "azure",
    "gcp",
    "terraform",

    # Cyber Security
    "cyber security",
    "network security",
    "penetration testing",
    "ethical hacking",
    "nmap",
    "wireshark",
    "burp suite",
    "metasploit",
    "kali linux",
    "snort",
    "owasp",
    "firewall",

    # Data
    "excel",
    "power bi",
    "tableau",

    # Mobile
    "android",
    "flutter",
    "react native",

    # Concepts
    "oop",
    "object oriented programming",
    "data structures",
    "algorithms",
    "operating system",
    "dbms",
    "computer networks",
    "cryptography",
    "rest api",
    "api",

    # Soft Skills
    "communication",
    "leadership",
    "problem solving",
    "teamwork",
    "critical thinking",
    "time management"
}


def preprocess_text(text: str) -> str:
    """
    Normalize text for matching.
    """
    text = text.lower()
    text = re.sub(r"[^a-z0-9#+.\- ]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_skills(text: str):
    """
    Extract known skills from resume/job description.
    """
    cleaned = preprocess_text(text)

    found = set()

    for skill in SKILLS:
        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, cleaned):
            found.add(skill)

    return sorted(found)