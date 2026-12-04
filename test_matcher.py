from app.services.matcher import calculate_skill_match

resume_skills = [
    "Python",
    "SQL",
    "Machine Learning"
]

required_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "Java"
]

preferred_skills = [
    "FastAPI",
    "Docker"
]

result = calculate_skill_match(
    resume_skills,
    required_skills,
    preferred_skills
)

print("\nRESUME MATCHING RESULTS")
print("-----------------------")

for key, value in result.items():
    print(f"{key}: {value}")
