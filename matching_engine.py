from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from app.services.skill_extractor import extract_skills
from app.services.experience_extractor import extract_experience

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def compute_match(resume_text: str, job_text: str):

    # Extract skills
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    # AI Embeddings
    resume_embedding = model.encode([resume_text])
    job_embedding = model.encode([job_text])

    # Semantic similarity
    semantic_score = cosine_similarity(resume_embedding, job_embedding)[0][0]

    # Skill overlap
    matched = list(set(resume_skills) & set(job_skills))
    missing = list(set(job_skills) - set(resume_skills))

    skill_score = len(matched) / max(len(job_skills), 1)

    # Final weighted score
    final_score = (semantic_score * 0.7 + skill_score * 0.3) * 100

    # Extract experience
    experience = extract_experience(resume_text)

    # Recommendation logic
    if final_score >= 85:
        recommendation = "Excellent match. Highly recommended candidate."
    elif final_score >= 70:
        recommendation = "Good match. Suitable for interview."
    elif final_score >= 50:
        recommendation = "Average match. Candidate missing some skills."
    else:
        recommendation = "Low match. Not recommended."

    return {
        "match_score": round(float(final_score), 2),
        "matched_skills": matched,
        "missing_skills": missing,
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "experience_years": experience,
        "recommendation": recommendation
    }