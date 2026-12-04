from google import genai
from app.core.config import GEMINI_API_KEY


if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_resume_recommendations(
    resume_text: str,
    job_description: str,
    matching_results: dict
) -> str:

    prompt = f'''
You are an AI resume analysis assistant.

Analyze the following candidate resume against the job description.

CANDIDATE RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

SKILL MATCHING RESULTS:
{matching_results}

Provide the following analysis:

1. Resume strengths relevant to this job.
2. Missing required skills.
3. Missing preferred skills.
4. Specific resume improvement suggestions.
5. Suggestions for improving existing resume bullet points.
6. Skills the candidate could consider learning.

Important rules:
- Do not invent candidate experience or qualifications.
- Do not claim the candidate has skills that are not in the resume.
- Clearly distinguish existing skills from suggested skills.
- Give practical and honest recommendations.
- Use simple professional English.
'''

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
def generate_interview_questions(
    resume_text: str,
    job_description: str,
    matching_results: dict
) -> str:

    prompt = f'''
You are an experienced technical interviewer.

Generate interview preparation questions based on the following information.

CANDIDATE RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

SKILL MATCHING RESULTS:
{matching_results}

Generate:

1. Five technical questions based on the candidate's existing skills.
2. Three questions related to the target job role.
3. Three questions covering missing required or preferred skills.
4. Two questions about the candidate's projects or practical experience.

For every question, provide:
- The interview question.
- What the interviewer expects to assess.
- A sample answer for practice.

Important rules:
- Do not invent candidate experience or projects.
- Clearly label sample answers as examples.
- Keep answers suitable for a fresher or junior candidate.
- Use simple professional English.
- Avoid repeating questions.
'''

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
