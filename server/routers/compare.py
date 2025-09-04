from fastapi import APIRouter
from models.schemas import CompareRequest, CompareResponse
from services.compare_service import compare

router = APIRouter(prefix="/compare", tags=["compare"])

@router.post("", response_model=CompareResponse)
def compare_endpoint(req: CompareRequest):
    return compare(req)
