from sqlalchemy import Column, String, Text
from app.database import Base
import uuid

class Job(Base):

    __tablename__ = "jobs"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String(255))
    description = Column(Text)
    required_skills = Column(Text)