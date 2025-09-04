from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.db import get_db
from models import models, schemas

router = APIRouter(prefix="/colleges", tags=["colleges"])


@router.get("/", response_model=list[schemas.DbCollege])
def list_colleges(db: Session = Depends(get_db)):
    return db.query(models.College).all()


@router.get("/{college_id}", response_model=schemas.DbCollege)
def get_college(college_id: int, db: Session = Depends(get_db)):
    college = db.query(models.College).filter(models.College.id == college_id).first()
    if not college:
        raise HTTPException(status_code=404, detail="College not found")
    return college


@router.post("/", response_model=schemas.DbCollege)
def create_college(college: schemas.DbCollegeCreate, db: Session = Depends(get_db)):
    new_college = models.College(**college.model_dump())
    db.add(new_college)
    db.commit()
    db.refresh(new_college)
    return new_college
