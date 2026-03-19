from fastapi import APIRouter, HTTPException
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.models import ProfileData, MedievalCV
from app.services.llm import transform_to_medieval

limiter = Limiter(key_func=get_remote_address)
router = APIRouter()


@router.post("/transform", response_model=MedievalCV)
async def transform_cv(profile: ProfileData) -> MedievalCV:
    try:
        return await transform_to_medieval(profile)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
