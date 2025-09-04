from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.db import get_db
from models import models, schemas

router = APIRouter(prefix="/saved", tags=["saved"])

@router.post("/{user_id}/{college_id}", response_model=schemas.SavedCollege)
def save_college(user_id: int, college_id: int, db: Session = Depends(get_db)):
    user = db.get(models.User, user_id)
    college = db.get(models.College, college_id)
    if not user or not college:
        raise HTTPException(status_code=404, detail="User or College not found")

    existing = (
        db.query(models.SavedCollege)
        .filter(models.SavedCollege.user_id == user_id, models.SavedCollege.college_id == college_id)
        .first()
    )
    if existing:
        return existing

    saved = models.SavedCollege(user_id=user_id, college_id=college_id)
    db.add(saved)
    db.commit()
    db.refresh(saved)
    return saved

@router.delete("/{user_id}/{college_id}")
def unsave_college(user_id: int, college_id: int, db: Session = Depends(get_db)):
    saved = (
        db.query(models.SavedCollege)
        .filter(models.SavedCollege.user_id == user_id, models.SavedCollege.college_id == college_id)
        .first()
    )
    if not saved:
        raise HTTPException(status_code=404, detail="Saved record not found")
    db.delete(saved)
    db.commit()
    return {"message": "College unsaved successfully"}

@router.get("/{user_id}", response_model=list[schemas.DbCollege])
def get_saved_colleges(user_id: int, db: Session = Depends(get_db)):
    saved = (
        db.query(models.SavedCollege)
        .filter(models.SavedCollege.user_id == user_id)
        .all()
    )
    colleges = [db.get(models.College, s.college_id) for s in saved]
    return [c for c in colleges if c is not None]
