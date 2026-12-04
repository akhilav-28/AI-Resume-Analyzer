import pymupdf

doc = pymupdf.open()
page = doc.new_page()

page.insert_text(
    (72, 72),
    "AKHIL A V\nPython Developer\nSkills: Python, SQL, Machine Learning\nEducation: Integrated MSc Computer Science"
)

doc.save("sample_resume.pdf")
doc.close()

print("Sample resume PDF created successfully!")
