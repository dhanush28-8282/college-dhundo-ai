from models.schemas import PlacementQuery, PlacementResponse
from data.data_service import get_college_by_id

def placement_insights(q: PlacementQuery) -> PlacementResponse:
    col = get_college_by_id(q.college_id)
    if not col:
        raise ValueError("College not found")

    p = col.placements
    summary = (
        f"{col.name} placements — Avg LPA: {p.get('avg_lpa', 0)} | "
        f"Median: {p.get('median_lpa', 0)} | Top: {p.get('top_lpa', 0)}."
    )
    return PlacementResponse(college=col, summary=summary)
