from pydantic import BaseModel
from typing import List

class ResumeParsed(BaseModel):

    resume_id: str
    skills: List[str]
    experience_years: int