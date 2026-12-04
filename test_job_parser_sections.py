from app.services.job_parser import extract_job_information

job_description = '''
Backend Developer

Required Skills:
- Python programming
- SQL database knowledge
- Java programming

Preferred Skills:
- FastAPI
- Docker
- AWS

Education:
- Bachelor's degree in Computer Science

Experience:
- 2+ years of experience
'''

result = extract_job_information(job_description)

print("\nJOB PARSER TEST")
print("================")

for key, value in result.items():
    print(f"{key}: {value}")
