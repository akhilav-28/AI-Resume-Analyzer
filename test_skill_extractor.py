from app.services.skill_extractor import extract_skills, get_all_skills

sample_text = """
Python Developer
Skills: Python, SQL, JavaScript, Machine Learning,
FastAPI, Streamlit, MySQL, Git, Docker, Pandas.
"""

result = extract_skills(sample_text)

print("\nSKILL EXTRACTION RESULTS")
print("------------------------")

for category, skills in result.items():
    print(f"{category}: {skills}")

print("\nALL DETECTED SKILLS")
print("-------------------")
print(get_all_skills(sample_text))
