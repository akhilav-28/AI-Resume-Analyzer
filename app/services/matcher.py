from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# Load the semantic model only when required
semantic_model = None


def get_semantic_model():
    global semantic_model

    if semantic_model is None:
        semantic_model = SentenceTransformer("all-MiniLM-L6-v2")

    return semantic_model


# Standardize common skill abbreviations
SKILL_ALIASES = {
    "ml": "Machine Learning",
    "machine learning": "Machine Learning",
    "nlp": "Natural Language Processing",
    "postgres": "PostgreSQL",
    "postgresql": "PostgreSQL",
    "js": "JavaScript",
    "javascript": "JavaScript",
    "py": "Python"
}


def normalize_skill(skill: str) -> str:
    cleaned_skill = skill.strip().lower()
    return SKILL_ALIASES.get(cleaned_skill, skill.strip())


def calculate_semantic_similarity(
    resume_skills: list,
    job_skills: list,
    threshold: float = 0.75
) -> dict:

    if not resume_skills or not job_skills:
        return {
            "matched_skills": [],
            "unmatched_resume_skills": resume_skills,
            "unmatched_job_skills": job_skills
        }

    resume_normalized = [normalize_skill(s) for s in resume_skills]
    job_normalized = [normalize_skill(s) for s in job_skills]

    model = get_semantic_model()

    resume_embeddings = model.encode(resume_normalized)
    job_embeddings = model.encode(job_normalized)

    similarity_matrix = cosine_similarity(
        resume_embeddings,
        job_embeddings
    )

    # Create all possible matching pairs
    candidates = []

    for i in range(len(resume_skills)):
        for j in range(len(job_skills)):
            score = float(similarity_matrix[i][j])
            candidates.append((score, i, j))

    # Highest similarity pairs are considered first
    candidates.sort(reverse=True)

    matched_resume = set()
    matched_job = set()
    matched_skills = []

    # Greedy one-to-one matching
    for score, i, j in candidates:

        if score < threshold:
            continue

        if i in matched_resume or j in matched_job:
            continue

        matched_resume.add(i)
        matched_job.add(j)

        matched_skills.append({
            "resume_skill": resume_skills[i],
            "job_skill": job_skills[j],
            "similarity": round(score, 4)
        })

    return {
        "matched_skills": matched_skills,
        "unmatched_resume_skills": [
            resume_skills[i]
            for i in range(len(resume_skills))
            if i not in matched_resume
        ],
        "unmatched_job_skills": [
            job_skills[j]
            for j in range(len(job_skills))
            if j not in matched_job
        ]
    }


def calculate_skill_match(
    resume_skills: list,
    required_skills: list,
    preferred_skills: list
) -> dict:

    resume_set = {
        normalize_skill(skill).lower()
        for skill in resume_skills
    }

    required_set = {
        normalize_skill(skill).lower()
        for skill in required_skills
    }

    preferred_set = {
        normalize_skill(skill).lower()
        for skill in preferred_skills
    }

    matched_required = required_set & resume_set
    matched_preferred = preferred_set & resume_set

    missing_required = required_set - resume_set
    missing_preferred = preferred_set - resume_set

    required_score = (
        len(matched_required) / len(required_set) * 100
        if required_set else 0
    )

    preferred_score = (
        len(matched_preferred) / len(preferred_set) * 100
        if preferred_set else 0
    )

    if required_set and preferred_set:
        overall_score = required_score * 0.8 + preferred_score * 0.2
    elif required_set:
        overall_score = required_score
    elif preferred_set:
        overall_score = preferred_score
    else:
        overall_score = 0

    return {
        "required_skill_score": round(required_score, 2),
        "preferred_skill_score": round(preferred_score, 2),
        "overall_match_score": round(overall_score, 2),
        "matched_required_skills": sorted(matched_required),
        "missing_required_skills": sorted(missing_required),
        "matched_preferred_skills": sorted(matched_preferred),
        "missing_preferred_skills": sorted(missing_preferred)
    }
