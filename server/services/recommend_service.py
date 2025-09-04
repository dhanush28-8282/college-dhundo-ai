from typing import List, Tuple
from models.schemas import RecommendRequest, RecommendResponse, RecommendItem, College
from data.data_service import get_all_colleges

INTEREST_TO_BRANCH = {
    "ai": ["AI", "CSE"],
    "ml": ["AI", "CSE"],
    "data science": ["AI", "CSE", "IT"],
    "software": ["CSE", "IT"],
    "electronics": ["ECE", "EE"],
    "mechanical": ["ME"],
}

def _similarity(a: str, b: str) -> float:
    return 1.0 if a.lower() == b.lower() else 0.0

def score_college(student_branches: List[str], pref_loc: str | None, budget: int | None, college: College) -> Tuple[float, List[str]]:
    score = 0.0
    reasons: List[str] = []

    if student_branches:
        if any(br in college.branches for br in student_branches):
            score += 0.4
            reasons.append("Has your interested branch")

    if pref_loc:
        if _similarity(pref_loc, college.location) > 0.5:
            score += 0.2
            reasons.append(f"Matches preferred location: {college.location}")

    if budget:
        if college.fees_per_year <= budget:
            score += 0.2
            reasons.append("Within budget")
        else:
            score -= 0.1
            reasons.append("Above your budget")

    score += max(0.0, 0.2 - college.ranking * 0.002)
    score += min(0.2, college.placements.get("avg_lpa", 0) / 100)

    return score, reasons

def recommend(req: RecommendRequest) -> RecommendResponse:
    s = req.student
    interests = [i.lower() for i in (s.interests or [])]
    branches: List[str] = []
    for i in interests:
        branches += INTEREST_TO_BRANCH.get(i, [])
    branches = sorted(list(set(branches)))

    results: List[RecommendItem] = []
    for c in get_all_colleges():
        sc, reasons = score_college(branches, s.preferred_location, s.budget_per_year, c)
        results.append(RecommendItem(college=c, score=round(sc, 4), reasons=reasons))

    results.sort(key=lambda x: x.score, reverse=True)
    return RecommendResponse(results=results[: req.top_k])
