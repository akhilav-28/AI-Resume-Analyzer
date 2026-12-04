from app.services.ai_recommendations import generate_interview_questions

resume_text = '''
AKHIL A V
Python Developer
Skills: Python, SQL, Machine Learning
Education: Integrated MSc Computer Science
'''

job_description = '''
Python Developer

Requirements:
- Python
- SQL
- Machine Learning
- Java

Preferred:
- FastAPI
- Docker
'''

matching_results = {
    "required_skill_score": 75.0,
    "preferred_skill_score": 0.0,
    "overall_match_score": 60.0,
    "matched_required_skills": [
        "Python", "SQL", "Machine Learning"
    ],
    "missing_required_skills": ["Java"],
    "matched_preferred_skills": [],
    "missing_preferred_skills": ["FastAPI", "Docker"]
}

result = generate_interview_questions(
    resume_text,
    job_description,
    matching_results
)

print("\nAI INTERVIEW QUESTIONS")
print("----------------------")
print(result)
