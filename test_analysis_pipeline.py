from app.services.analysis_pipeline import analyze_resume

job_description = '''
Python Developer

Requirements:
- Strong knowledge of Python and SQL.
- Knowledge of Machine Learning.
- Java programming.
- Bachelor's degree in Computer Science.
- 1+ years of experience.

Preferred:
- Experience with FastAPI and Docker.
'''

result = analyze_resume(
    "sample_resume.pdf",
    job_description,
    include_ai=False
)

print("\nRULE-BASED MATCHING")
print(result["matching_results"])

print("\nSEMANTIC MATCHING")
print(result["semantic_matching_results"])

print("\nAI RECOMMENDATIONS")
print(result["ai_recommendations"])
