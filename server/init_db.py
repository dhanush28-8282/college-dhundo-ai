# server/init_db.py
from core.db import Base, engine
from models.models import User, College, SavedCollege

print("Creating database...")
Base.metadata.create_all(bind=engine)
print("Done ✅")
