from fastapi import APIRouter, HTTPException
from models.schemas import PlacementQuery, PlacementResponse
from services.placement_service import placement_insights

router = APIRouter(prefix="/placements", tags=["placements"])

@router.post("/insights", response_model=PlacementResponse)
def placements(req: PlacementQuery):
    try:
        return placement_insights(req)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
