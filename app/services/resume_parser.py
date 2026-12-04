import spacy
import re

nlp = spacy.load("en_core_web_sm")


def extract_resume_information(text: str) -> dict:

    doc = nlp(text)

    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    name = None
    job_title = None
    skills = []
    education = None

    # Extract candidate name from the first line
    if lines:
        first_line = lines[0]

        if (
            len(first_line.split()) <= 5
            and re.fullmatch(r"[A-Za-z][A-Za-z .'-]*", first_line)
        ):
            name = first_line

    # Use spaCy as a fallback
    if not name:
        for entity in doc.ents:
            if entity.label_ == "PERSON":
                name = entity.text
                break

    # Extract job title
    if len(lines) >= 2:
        job_title = lines[1]

    # Extract skills
    known_skills = [
        "Python",
        "Java",
        "JavaScript",
        "SQL",
        "Machine Learning",
        "Deep Learning",
        "NLP",
        "Data Analysis",
        "FastAPI",
        "Streamlit"
    ]

    text_lower = text.lower()

    for skill in known_skills:
        if skill.lower() in text_lower:
            skills.append(skill)

    # Extract education
    for line in lines:
        if any(word in line.lower() for word in [
            "degree", "bachelor", "master", "msc",
            "b.tech", "computer science", "university"
        ]):
            education = line
            break

    return {
        "name": name,
        "job_title": job_title,
        "skills": skills,
        "education": education
    }
