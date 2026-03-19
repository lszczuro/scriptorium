import sys
from typing import Literal
from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.models import MedievalCV
from app.services.llm import analyze_profile, generate_medieval_cv

limiter = Limiter(key_func=get_remote_address)
router = APIRouter()


class GenerateCVRequest(BaseModel):
    linkedin_text: str
    cv_language: Literal["en", "pl"] = "en"


@router.post("/generate", response_model=MedievalCV)
@limiter.limit("10/minute")
async def generate_cv(request: Request, body: GenerateCVRequest) -> MedievalCV:
    text = body.linkedin_text
    if len(text) < 20:
        raise HTTPException(status_code=422, detail="linkedin_text must be at least 20 characters")
    if len(text) > 3000:
        raise HTTPException(status_code=422, detail="linkedin_text must be at most 3000 characters")

    try:
        profile = await analyze_profile(text)
        return await generate_medieval_cv(profile, language=body.cv_language)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        print(f"ERROR /api/cv/generate: {e}", file=sys.stderr)
        raise HTTPException(status_code=500, detail="Internal server error")
