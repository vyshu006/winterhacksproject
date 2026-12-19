
from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
import shutil
import uuid

app = FastAPI(title="Andaaz Se")

# Folder where uploaded videos will be stored
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "Welcome to Andaaz Se!",
        "status": "Backend is running successfully"
    }


# API to upload cooking videos
@app.post("/upload-video")
async def upload_video(video: UploadFile = File(...)):

    # Check the file extension
    allowed_extensions = [".mp4", ".mov", ".mkv", ".webm"]
    extension = Path(video.filename).suffix.lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Unsupported video format"
        )

    # Generate a unique filename
    filename = f"{uuid.uuid4()}{extension}"

    # Save the video
    file_path = UPLOAD_DIR / filename

    with file_path.open("wb") as buffer:
        shutil.copyfileobj(video.file, buffer)

    return {
        "message": "Video uploaded successfully!",
        "filename": filename
    }

