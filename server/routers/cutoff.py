from fastapi import APIRouter
from models.schemas import CutoffPredictRequest, CutoffPredictResponse
from services.cutoff_service import predict_cutoff

router = APIRouter(prefix="/cutoff", tags=["cutoff"])

@router.post("/predict", response_model=CutoffPredictResponse)
def cutoff_predict(req: CutoffPredictRequest):
    return predict_cutoff(req)
