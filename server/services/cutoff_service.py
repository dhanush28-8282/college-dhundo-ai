from models.schemas import CutoffPredictRequest, CutoffPredictResponse
from data.data_service import get_college_by_id

def predict_cutoff(req: CutoffPredictRequest) -> CutoffPredictResponse:
    col = get_college_by_id(req.college_id)
    if not col:
        return CutoffPredictResponse(eligible=False, chance_percent=0.0, explanation="College not found")

    branch_cut = col.cutoffs.get(req.branch)
    if not branch_cut:
        return CutoffPredictResponse(eligible=False, chance_percent=0.0, explanation="Branch not found at this college")

    category = req.student.category or "OPEN"
    required = branch_cut.get(category) or branch_cut.get("OPEN")

    jee = req.student.exams.get("JEE", 0.0)
    cet = req.student.exams.get("CET", 0.0)
    score = max(jee, cet)

    if score <= 0:
        return CutoffPredictResponse(eligible=False, chance_percent=0.0, explanation="No exam score provided")

    diff = score - required
    chance = max(5.0, min(95.0, 50.0 + diff * 2.0))
    eligible = diff >= 0

    explanation = (
        f"Required ~{required}% for {req.branch} ({category}). Your best score is {score}%. "
        f"Estimated chance: {chance:.1f}%."
    )

    return CutoffPredictResponse(eligible=eligible, chance_percent=round(chance, 1), explanation=explanation)
