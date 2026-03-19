from pydantic import BaseModel
from typing import Optional


class ProfileData(BaseModel):
    name: str
    title: str
    summary: str
    skills: list[str]
    experience: list[dict]
    education: list[dict]
    languages: Optional[list[str]] = None


class MedievalCV(BaseModel):
    herald_name: str
    noble_title: str
    sworn_oath: str
    mastered_arts: list[str]
    chronicles: list[dict]
    scholarly_pursuits: list[dict]
    tongues: Optional[list[str]] = None
