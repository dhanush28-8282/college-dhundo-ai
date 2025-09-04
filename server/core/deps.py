from fastapi import HTTPException
from config import settings

def get_settings():
    if settings is None:
        raise HTTPException(status_code=500, detail="Settings not loaded")
    return settings
