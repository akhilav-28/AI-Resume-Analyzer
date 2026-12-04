from app.services.resume_parser import extract_resume_information
from app.services.pdf_extractor import extract_text_from_pdf

text = extract_text_from_pdf("sample_resume.pdf")

result = extract_resume_information(text)

print("\nRESUME INFORMATION")
print("------------------")

for key, value in result.items():
    print(f"{key}: {value}")
