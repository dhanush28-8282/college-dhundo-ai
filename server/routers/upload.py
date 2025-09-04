# server/routers/upload.py
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from pathlib import Path
import uuid
import shutil

router = APIRouter(tags=["upload"], prefix="/upload")

UPLOAD_DIR = Path(__file__).resolve().parent.parent / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

ALLOWED = {
    "application/pdf",
    "image/png",
    "image/jpeg",
    "text/plain",
}

@router.post("")
async def upload_file(file: UploadFile = File(...)):
    if file.content_type not in ALLOWED:
        raise HTTPException(status_code=400, detail=f"Unsupported file type: {file.content_type}")

    file_id = f"{uuid.uuid4().hex}_{file.filename}"
    dest = UPLOAD_DIR / file_id

    with dest.open("wb") as out:
        shutil.copyfileobj(file.file, out)

    return JSONResponse({
        "fileId": file_id,
        "filename": file.filename,
        "contentType": file.content_type,
        "size": dest.stat().st_size
    })
