from fastapi import APIRouter, UploadFile, File, Form
from app.services.resume_parser import parse_resume_file
from app.services.matching_engine import compute_match

router = APIRouter(prefix="/ai", tags=["AI Matching"])


@router.post("/match")
async def match_resume_job(
        resume: UploadFile = File(...),
        job_description: str = Form(...)
):

    # Extract resume text
    resume_text = await parse_resume_file(resume)

    # Run AI matching
    result = compute_match(resume_text, job_description)

    return result