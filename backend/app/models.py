from typing import Optional
from pydantic import BaseModel, field_validator


class ProfileData(BaseModel):
    name_guess: Optional[str] = None
    role: Optional[str] = None
    years_exp: Optional[int] = None
    industry: Optional[str] = None
    top_skills: list[str] = []
    key_achievements: list[str] = []
    personality_traits: list[str] = []
    origin_hint: Optional[str] = None

    @field_validator("top_skills", "key_achievements", "personality_traits", mode="before")
    @classmethod
    def null_to_empty_list(cls, v):
        return v if v is not None else []


class CVSection(BaseModel):
    heading: str
    body: str


class MedievalCV(BaseModel):
    name: Optional[str] = None
    title: Optional[str] = None
    sections: list[CVSection] = []
    colophon: Optional[str] = None
