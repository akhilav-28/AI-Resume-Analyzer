import re

KNOWN_SKILLS = [
    "Machine Learning",
    "Natural Language Processing",
    "JavaScript",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Data Analysis",
    "Jupyter Notebook",
    "PostgreSQL",
    "Java",
    "Python",
    "SQL",
    "FastAPI",
    "Streamlit",
    "Flask",
    "Django",
    "Pandas",
    "NumPy",
    "Docker",
    "AWS",
    "Azure",
    "Git",
    "MySQL",
    "MongoDB",
    "Firebase",
    "Deep Learning",
    "NLP"
]

PREFERRED_HEADERS = [
    "preferred",
    "nice to have",
    "nice-to-have",
    "bonus skills",
    "optional skills",
    "desired skills"
]

REQUIRED_HEADERS = [
    "required",
    "requirements",
    "qualifications",
    "mandatory skills",
    "must have",
    "must-have"
]


def detect_skills_in_line(line: str) -> list:
    found = []

    for skill in KNOWN_SKILLS:
        pattern = (
            r"(?<![a-zA-Z0-9+#])"
            + re.escape(skill).replace(r"\ ", r"\s+")
            + r"(?![a-zA-Z0-9+#])"
        )

        if re.search(pattern, line, re.IGNORECASE):
            found.append(skill)

    return found


def extract_job_information(text: str) -> dict:

    lines = [line.strip() for line in text.splitlines() if line.strip()]

    job_title = lines[0] if lines else None

    required_skills = []
    preferred_skills = []

    current_section = "required"

    for line in lines:

        line_lower = line.lower().strip()

        # Identify section headings
        if any(header in line_lower for header in PREFERRED_HEADERS):
            current_section = "preferred"
            continue

        if any(header in line_lower for header in REQUIRED_HEADERS):
            current_section = "required"
            continue

        # Identify skills in the current section
        detected_skills = detect_skills_in_line(line)

        for skill in detected_skills:
            if current_section == "preferred":
                if skill not in preferred_skills:
                    preferred_skills.append(skill)
            else:
                if skill not in required_skills:
                    required_skills.append(skill)

    # Extract education information
    education = None

    for line in lines:
        if any(word in line.lower() for word in [
            "degree", "bachelor", "master", "b.tech",
            "computer science", "qualification"
        ]):
            education = re.sub(r"^[\s\-\*]+", "", line)
            break

    # Extract experience duration
    experience = None

    experience_match = re.search(
        r"(\d+\+?\s*(?:years?|months?)\s+(?:of\s+)?experience)",
        text,
        re.IGNORECASE
    )

    if experience_match:
        experience = experience_match.group(1)

    return {
        "job_title": job_title,
        "required_skills": required_skills,
        "preferred_skills": preferred_skills,
        "education": education,
        "experience": experience
    }

