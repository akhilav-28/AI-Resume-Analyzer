from app.services.pdf_extractor import extract_text_from_pdf
from app.services.resume_parser import extract_resume_information
from app.services.job_parser import extract_job_information
from app.services.skill_extractor import extract_skills, get_all_skills
from app.services.matcher import (
    calculate_skill_match,
    calculate_semantic_similarity
)
from app.services.ai_recommendations import (
    generate_resume_recommendations,
    generate_interview_questions
)


def analyze_resume(
    pdf_path: str,
    job_description: str,
    include_ai: bool = True
) -> dict:

    # 1. Extract resume text
    resume_text = extract_text_from_pdf(pdf_path)

    if not resume_text.strip():
        raise ValueError("No readable text found in the resume PDF")

    if not job_description.strip():
        raise ValueError("Job description cannot be empty")

    # 2. Parse resume and job information
    resume_info = extract_resume_information(resume_text)
    job_info = extract_job_information(job_description)

    # 3. Extract categorized skills
    resume_skill_categories = extract_skills(resume_text)
    job_skill_categories = extract_skills(job_description)

    # 4. Get all skills
    resume_skills = get_all_skills(resume_text)
    job_skills = get_all_skills(job_description)

    # 5. Rule-based skill matching
    matching_results = calculate_skill_match(
        resume_skills,
        job_info["required_skills"],
        job_info["preferred_skills"]
    )

    # 6. Semantic skill matching
    semantic_results = calculate_semantic_similarity(
        resume_skills,
        job_skills
    )

    # 7. Generate AI content only when requested
    recommendations = None
    interview_questions = None

    if include_ai:
        recommendations = generate_resume_recommendations(
            resume_text,
            job_description,
            matching_results
        )

        interview_questions = generate_interview_questions(
            resume_text,
            job_description,
            matching_results
        )

    # 8. Return complete analysis
    return {
        "resume_information": resume_info,
        "job_information": job_info,
        "resume_skill_categories": resume_skill_categories,
        "job_skill_categories": job_skill_categories,
        "matching_results": matching_results,
        "semantic_matching_results": semantic_results,
        "ai_recommendations": recommendations,
        "interview_questions": interview_questions
    }
