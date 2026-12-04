from app.services.matcher import calculate_semantic_similarity

resume_skills = [
    "ML",
    "NLP",
    "Postgres",
    "Python",
    "Java"
]

job_skills = [
    "Machine Learning",
    "Natural Language Processing",
    "PostgreSQL",
    "Python",
    "JavaScript"
]

result = calculate_semantic_similarity(
    resume_skills,
    job_skills
)

print("\nIMPROVED SEMANTIC MATCHING")
print("--------------------------")

for item in result["matched_skills"]:
    print(item)

print("\nUnmatched resume skills:")
print(result["unmatched_resume_skills"])

print("\nUnmatched job skills:")
print(result["unmatched_job_skills"])
