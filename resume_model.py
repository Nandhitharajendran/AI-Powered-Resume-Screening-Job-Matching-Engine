from sqlalchemy import Column, String, Text
from app.database import Base
import uuid

class Resume(Base):

    __tablename__ = "resumes"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    text = Column(Text)
    skills = Column(Text)