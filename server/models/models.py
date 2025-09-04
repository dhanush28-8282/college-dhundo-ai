# server/models/models.py
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from core.db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    google_id = Column(String, unique=True, index=True, nullable=True)
    name = Column(String, nullable=True)
    email = Column(String, unique=True, index=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    saved_colleges = relationship("SavedCollege", back_populates="user", cascade="all, delete-orphan")

class College(Base):
    __tablename__ = "colleges"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    location = Column(String, index=True, nullable=True)
    cutoff = Column(Float, nullable=True)
    placements = Column(Float, nullable=True)  # e.g., placement rate or average package
    ranking = Column(Integer, nullable=True)

    saved_by = relationship("SavedCollege", back_populates="college", cascade="all, delete-orphan")

class SavedCollege(Base):
    __tablename__ = "saved_colleges"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    college_id = Column(Integer, ForeignKey("colleges.id"), nullable=False)

    user = relationship("User", back_populates="saved_colleges")
    college = relationship("College", back_populates="saved_by")
