# models/schemas.py
from pydantic import BaseModel
from typing import Optional

# ===== User =====
class UserBase(BaseModel):
    email: str

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id: int

    class Config:
        orm_mode = True


# ===== College =====
class CollegeBase(BaseModel):
    name: str
    location: str
    fees_per_year: int
    ranking: int

class CollegeCreate(CollegeBase):
    pass

class CollegeRead(CollegeBase):
    id: int

    class Config:
        orm_mode = True


# ===== Saved Colleges (favorites) =====
class SavedCollegeBase(BaseModel):
    user_id: int
    college_id: int

class SavedCollegeCreate(SavedCollegeBase):
    pass

class SavedCollegeRead(SavedCollegeBase):
    id: int

    class Config:
        orm_mode = True
