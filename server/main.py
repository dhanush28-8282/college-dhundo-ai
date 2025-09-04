from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.config import settings
from routers import (
    health,
    chat,
    recommend,
    cutoff,
    placements,
    compare,
    upload,
    users,
    colleges,
    saved,
)

app = FastAPI(title=settings.APP_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(health.router)
app.include_router(chat.router)
app.include_router(recommend.router)
app.include_router(cutoff.router)
app.include_router(placements.router)
app.include_router(compare.router)
app.include_router(upload.router)
app.include_router(users.router)
app.include_router(colleges.router)
app.include_router(saved.router)

@app.get("/")
def root():
    return {
        "app": settings.APP_NAME,
        "status": "ok",
        "routes": [
            "/health/ping",
            "/chat",
            "/recommend",
            "/cutoff/predict",
            "/placements/insights",
            "/compare",
            "/upload",
            "/users/register",
            "/users/{user_id}",
            "/colleges/",
            "/colleges/{college_id}",
            "/saved/{user_id}",
        ],
    }
