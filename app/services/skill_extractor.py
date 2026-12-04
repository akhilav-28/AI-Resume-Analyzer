import re

SKILL_CATEGORIES = {
    "Programming Languages": [
        "Python", "Java", "JavaScript", "C++", "C", "SQL", "R"
    ],
    "AI and Machine Learning": [
        "Machine Learning", "Deep Learning",
        "NLP", "Natural Language Processing", "Data Analysis"
    ],
    "Frameworks and Libraries": [
        "FastAPI", "Streamlit", "Flask", "Django",
        "TensorFlow", "PyTorch", "Scikit-learn",
        "Pandas", "NumPy", "spaCy"
    ],
    "Databases": [
        "MySQL", "PostgreSQL", "MongoDB",
        "Firebase", "ChromaDB", "SQLite"
    ],
    "Tools and Platforms": [
        "Git", "GitHub", "Docker", "AWS",
        "Azure", "Jupyter Notebook", "VS Code"
    ]
}


def extract_skills(text: str) -> dict:
    extracted_skills = {}

    for category, skills in SKILL_CATEGORIES.items():
        matched_skills = []

        for skill in skills:
            pattern = (
                r"(?<![a-zA-Z0-9+#])"
                + re.escape(skill).replace(r"\ ", r"\s+")
                + r"(?![a-zA-Z0-9+#])"
            )

            if re.search(pattern, text, re.IGNORECASE):
                matched_skills.append(skill)

        extracted_skills[category] = matched_skills

    return extracted_skills


def get_all_skills(text: str) -> list:
    categorized_skills = extract_skills(text)

    all_skills = []

    for skills in categorized_skills.values():
        all_skills.extend(skills)

    return all_skills
