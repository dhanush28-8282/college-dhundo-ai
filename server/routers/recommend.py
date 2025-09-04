from fastapi import APIRouter
from models.schemas import RecommendRequest, RecommendResponse
from services.recommend_service import recommend

router = APIRouter(prefix="/recommend", tags=["recommend"])

@router.post("", response_model=RecommendResponse)
def recommend_endpoint(req: RecommendRequest):
    return recommend(req)
