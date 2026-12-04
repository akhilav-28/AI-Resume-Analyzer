import requests

url = "http://127.0.0.1:8000/upload-resume"

file_path = "sample_resume.pdf"

with open(file_path, "rb") as pdf:
    files = {
        "file": ("sample_resume.pdf", pdf, "application/pdf")
    }

    response = requests.post(url, files=files)

print("Status Code:", response.status_code)
print("API Response:")
print(response.json())
