from fastapi import APIRouter
from app.schemas.job_schema import JobCreate

router = APIRouter()

@router.post("/jobs")

async def create_job(job: JobCreate):

    return {
        "message": "job stored",
        "job": job
    }