from app.services.pdf_extractor import extract_text_from_pdf

text = extract_text_from_pdf("sample_resume.pdf")

print("\nEXTRACTED RESUME TEXT")
print("---------------------")
print(text)
