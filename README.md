# ResumeIQ — AI Resume Analyzer

An AI-powered resume analysis platform that evaluates resumes against job descriptions, identifies skill gaps, calculates skill-matching scores, and generates personalized recommendations and interview questions.

## Overview

ResumeIQ helps job seekers understand how well their resumes match specific job opportunities.

Users can upload a PDF resume and provide a job description. The application extracts resume information, identifies required and preferred skills, performs semantic skill comparison, and generates AI-powered career recommendations using Google Gemini.

## Features

- **Resume Upload:** Upload resumes in PDF format.
- **Resume Parsing:** Extract candidate information, skills, job title, and education.
- **Job Description Analysis:** Identify required skills, preferred skills, education, and experience.
- **Skill Extraction:** Automatically identify technical skills and categorize them.
- **Skill Matching:** Compare resume skills against job requirements.
- **Match Score:** Calculate required, preferred, and overall skill-matching scores.
- **Semantic Matching:** Compare skills using Sentence Transformers.
- **AI Recommendations:** Generate personalized resume improvement suggestions.
- **Interview Preparation:** Generate technical and role-based interview questions with sample answers.
- **Interactive Dashboard:** Display analysis results through a React frontend.

## Technology Stack

| Category | Technologies |
|---|---|
| Frontend | React.js, JavaScript, Tailwind CSS |
| Backend | Python, FastAPI |
| AI Integration | Google Gemini API |
| NLP | spaCy |
| Semantic Matching | Sentence Transformers |
| Machine Learning | Scikit-learn |
| PDF Processing | PyMuPDF |
| API Testing | FastAPI Swagger UI |
| Version Control | Git, GitHub |

## System Architecture

```text
             USER
               |
               v
       REACT FRONTEND
               |
               v
        FASTAPI BACKEND
               |
       +-------+-------+
       |               |
       v               v
  PDF EXTRACTION   JOB DESCRIPTION
       |               |
       v               v
  RESUME PARSER    JOB PARSER
       |               |
       +-------+-------+
               |
               v
        SKILL EXTRACTION
               |
               v
        SKILL MATCHING
               |
        +------+------+
        |             |
        v             v
  EXACT MATCHING  SEMANTIC MATCHING
        |             |
        +------+------+
               |
               v
        GOOGLE GEMINI AI
               |
               v
     RECOMMENDATIONS AND
      INTERVIEW QUESTIONS
               |
               v
       RESULTS DASHBOARD
```

## Project Structure

```text
AI Resume Analyzer/
│
├── app/
│   ├── api/
│   │   └── routes.py
│   ├── core/
│   │   └── config.py
│   ├── models/
│   │   └── schemas.py
│   ├── services/
│   │   ├── pdf_extractor.py
│   │   ├── resume_parser.py
│   │   ├── job_parser.py
│   │   ├── skill_extractor.py
│   │   ├── matcher.py
│   │   ├── ai_recommendations.py
│   │   └── analysis_pipeline.py
│   ├── utils/
│   └── main.py
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── tests/
├── uploads/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/akhilav-28/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```

### 2. Backend Setup

Create and activate a virtual environment.

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Download the spaCy English language model:

```powershell
python -m spacy download en_core_web_sm
```

### 3. Environment Configuration

Create a `.env` file in the project root using `.env.example` as a reference.

Configure the following variables:

```env
APP_NAME=AI Resume Analyzer
DEBUG=False
GEMINI_API_KEY=your_gemini_api_key
DATABASE_URL=your_database_url
```

Add your own API key. Never upload your `.env` file to GitHub.

### 4. Run the Backend

```powershell
python -m uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Frontend Setup

Open another terminal:

```powershell
cd frontend
npm install
```

Start the frontend:

```powershell
npm run dev
```

Frontend URL:

```text
http://localhost:5173/
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/health` | Backend health check |
| POST | `/upload-resume` | Upload and extract resume text |
| POST | `/analyze-resume` | Perform complete resume analysis |

Interactive API documentation is available through FastAPI Swagger UI at `/docs`.

## How It Works

1. The user uploads a PDF resume.
2. The application extracts text from the PDF.
3. Resume and job description information are parsed.
4. Technical skills are identified and categorized.
5. Resume skills are compared against job requirements.
6. Semantic similarity is calculated using Sentence Transformers.
7. Google Gemini generates recommendations and interview questions when AI analysis is enabled.
8. The React dashboard displays the results.

## Future Improvements

- Advanced resume parsing and information extraction.
- Support for additional resume file formats.
- More comprehensive skill taxonomy.
- Improved job-role recommendations.
- Resume scoring and optimization.
- User authentication and profile management.
- Resume analysis history.
- Deployment to cloud infrastructure.

## Author

**Akhil A V**

Integrated MSc Computer Science — Artificial Intelligence and Machine Learning

GitHub: [@akhilav-28](https://github.com/akhilav-28)

## License

This project is developed for educational and portfolio purposes.
