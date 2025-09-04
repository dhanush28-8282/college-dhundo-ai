from typing import Dict, List
from models.schemas import CompareRequest, CompareResponse, CompareItem
from data.data_service import get_college_by_id

DEFAULT_WEIGHTS = {"ranking": 0.4, "fees": 0.2, "placements": 0.4}

def _normalize(w: Dict[str, float]) -> Dict[str, float]:
    if not w:
        return DEFAULT_WEIGHTS
    s = sum(w.values())
    return {k: (v / s) for k, v in w.items()} if s else DEFAULT_WEIGHTS

def _score(col, w: Dict[str, float]) -> tuple[float, dict]:
    rank_score = max(0.0, 1.0 - min(col.ranking / 100.0, 1.0))
    fee_score = max(0.0, 1.0 - min(col.fees_per_year / 300000.0, 1.0))
    plc_score = min(col.placements.get("avg_lpa", 0) / 20.0, 1.0)

    breakdown = {
        "ranking": round(rank_score * w.get("ranking", 0), 4),
        "fees": round(fee_score * w.get("fees", 0), 4),
        "placements": round(plc_score * w.get("placements", 0), 4),
    }
    total = round(sum(breakdown.values()), 4)
    return total, breakdown

def compare(req: CompareRequest) -> CompareResponse:
    w = _normalize(req.weights or {})
    items: List[CompareItem] = []
    for cid in req.college_ids:
        col = get_college_by_id(cid)
        if not col:
            continue
        sc, br = _score(col, w)
        items.append(CompareItem(college=col, score=sc, breakdown=br))

    items.sort(key=lambda x: x.score, reverse=True)
    return CompareResponse(items=items, normalized_weights=w)
