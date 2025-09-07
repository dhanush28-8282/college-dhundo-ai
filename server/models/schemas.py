from typing import List, Dict, Optional
from pydantic import BaseModel, Field, ConfigDict

class ChatRequest(BaseModel):
    message: str = Field(min_length=1)
    mode: str = Field("hybrid", description="hybrid | cohere | rules | search")

class ChatResponse(BaseModel):
    reply: str
    sources: Optional[List[str]] = None
    mode: str

class UserBase(BaseModel):
    email: str
    name: Optional[str] = None
    google_id: Optional[str] = None

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class DbCollegeBase(BaseModel):
    name: str
    location: Optional[str] = None
    cutoff: Optional[float] = None
    placements: Optional[float] = None
    ranking: Optional[int] = None

class DbCollegeCreate(DbCollegeBase):
    pass

class DbCollege(DbCollegeBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class College(BaseModel):
    id: str
    name: str
    location: str
    fees_per_year: int
    ranking: int
    branches: List[str]
    cutoffs: Optional[Dict[str, Dict[str, float]]] = None
    placements: Optional[Dict[str, float]] = None

class SavedCollegeBase(BaseModel):
    user_id: int
    college_id: int

class SavedCollegeCreate(SavedCollegeBase):
    pass

class SavedCollege(SavedCollegeBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class StudentProfile(BaseModel):
    interests: Optional[List[str]] = None
    preferred_location: Optional[str] = None
    budget_per_year: Optional[int] = None
    category: Optional[str] = None
    exams: Dict[str, float] = Field(default_factory=dict)

class RecommendRequest(BaseModel):
    student: StudentProfile
    top_k: int = 5

class RecommendItem(BaseModel):
    college: College
    score: float
    reasons: List[str]

class RecommendResponse(BaseModel):
    results: List[RecommendItem]

class CutoffPredictRequest(BaseModel):
    college_id: str
    branch: str
    student: StudentProfile

class CutoffPredictResponse(BaseModel):
    eligible: bool
    chance_percent: float
    explanation: str

class PlacementQuery(BaseModel):
    college_id: str

class PlacementResponse(BaseModel):
    college: College
    summary: str

class CompareRequest(BaseModel):
    college_ids: List[str]
    weights: Optional[Dict[str, float]] = Field(default_factory=dict)

class CompareItem(BaseModel):
    college: College
    score: float
    breakdown: Dict[str, float]

class CompareResponse(BaseModel):
    items: List[CompareItem]
    normalized_weights: Dict[str, float]
