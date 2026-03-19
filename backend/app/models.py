from pydantic import BaseModel


class ProfileData(BaseModel):
    name_guess: str
    role: str
    years_exp: int
    industry: str
    top_skills: list[str]
    key_achievements: list[str]
    personality_traits: list[str]
    origin_hint: str


class CVSection(BaseModel):
    heading: str
    body: str


class MedievalCV(BaseModel):
    name: str
    title: str
    sections: list[CVSection]
    colophon: str
