from fastapi import APIRouter, UploadFile, File
from app.services.resume_parser import parse_resume_file
from app.services.skill_extractor import extract_skills
import uuid
from app.services.experience_extractor import extract_experience

router = APIRouter()

@router.post("/resume/upload")
async def upload_resume(file: UploadFile = File(...)):

    text = await parse_resume_file(file)

    skills = extract_skills(text)

    experience = extract_experience(text)

    return {
        "resume_id": str(uuid.uuid4()),
        "skills": skills,
        "experience_years": experience
    }