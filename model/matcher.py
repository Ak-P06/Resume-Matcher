# match.py
from model.text_extraction import extract_text
from model.text_processing import preprocess
from model.skill_extraction import extract_skill
from model.similarity import compute_match

def match_resume_to_job(resume_file, job_input, job_is_text=False):
    """
    Complete pipeline: Resume + Job -> match percentage + missing skills.
    
    Args:
        resume_file (str): Path to resume PDF/DOCX
        job_input (str): Path to job description file OR raw text
        job_is_text (bool): True if job_input is raw text, False if it's a file path
    
    Returns:
        match_percentage (float)
        missing_skills (list)
    """
    # 1️⃣ Extract text
    resume_text = extract_text(file_path=resume_file)
    
    if job_is_text:
        job_text = extract_text(raw_text=job_input)
    else:
        job_text = extract_text(file_path=job_input)
    
    # 2️⃣ Preprocess text
    resume_clean = preprocess(resume_text)
    job_clean = preprocess(job_text)
    
    # 3️⃣ Extract skills
    resume_skills = extract_skill(resume_clean)
    job_skills = extract_skill(job_clean)

    # 4️⃣ Compute match
    return compute_match(resume_skills, job_skills)
