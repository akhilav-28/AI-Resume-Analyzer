from app.services.job_parser import extract_job_information

with open("sample_job.txt", "r", encoding="utf-8") as file:
    job_text = file.read()

result = extract_job_information(job_text)

print("\nJOB DESCRIPTION ANALYSIS")
print("------------------------")

for key, value in result.items():
    print(f"{key}: {value}")
