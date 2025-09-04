from typing import List, Optional
from models.schemas import College

# --- Dummy in-memory dataset ---
COLLEGES: List[College] = [
    College(
        id="C001",
        name="Tech Institute Mumbai",
        location="Mumbai",
        fees_per_year=180000,
        ranking=12,
        branches=["CSE", "ECE", "ME", "AI"],
        cutoffs={
            "CSE": {"OPEN": 90.0, "OBC": 85.0, "SC": 75.0},
            "AI": {"OPEN": 92.0, "OBC": 87.0, "SC": 77.0},
            "ECE": {"OPEN": 88.0, "OBC": 83.0, "SC": 72.0},
        },
        placements={"avg_lpa": 9.0, "median_lpa": 8.2, "top_lpa": 28.0},
    ),
    College(
        id="C002",
        name="Pune School of Engineering",
        location="Pune",
        fees_per_year=140000,
        ranking=22,
        branches=["CSE", "IT", "EE"],
        cutoffs={
            "CSE": {"OPEN": 85.0, "OBC": 80.0, "SC": 70.0},
            "IT": {"OPEN": 83.0, "OBC": 78.0, "SC": 68.0},
        },
        placements={"avg_lpa": 7.2, "median_lpa": 6.6, "top_lpa": 18.0},
    ),
    College(
        id="C003",
        name="Nashik Engineering College",
        location="Nashik",
        fees_per_year=110000,
        ranking=48,
        branches=["CSE", "CIVIL", "ME"],
        cutoffs={
            "CSE": {"OPEN": 78.0, "OBC": 72.0, "SC": 60.0},
            "ME": {"OPEN": 70.0, "OBC": 65.0, "SC": 55.0},
        },
        placements={"avg_lpa": 5.2, "median_lpa": 4.8, "top_lpa": 12.0},
    ),
]

def get_all_colleges() -> List[College]:
    return COLLEGES

def get_college_by_id(cid: str) -> Optional[College]:
    for c in COLLEGES:
        if c.id == cid:
            return c
    return None
