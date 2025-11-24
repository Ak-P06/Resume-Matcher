from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def compute_match(resume_skills, job_skills):
    # Missing skills
    missing_skills = list(set(job_skills) - set(resume_skills))

    # Convert skill lists to strings
    resume_str = " ".join(resume_skills)
    job_str = " ".join(job_skills)
    
    # TF-IDF vectorization
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([resume_str, job_str])
    
    # Cosine similarity
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    match_percentage = round(float(similarity[0][0]) * 100, 2)
    
    return match_percentage, missing_skills