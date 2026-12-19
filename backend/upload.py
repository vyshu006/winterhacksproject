
from fastapi import FastAPI, UploadFile, File, HTTPException
import boto3
import uuid
import os

app = FastAPI(title="Andaaz Se Video Upload")

# AWS S3 connection
s3 = boto3.client("s3", region_name="ap-south-1")

BUCKET_NAME = "andaaz-se-videos-uniqueid1"

@app.post("/upload-video")
async def upload_video(file: UploadFile = File(...)):

    # Allow only video files
    if not file.content_type or not file.content_type.startswith("video/"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a valid video file"
        )

    # Generate a unique filename
    extension = os.path.splitext(file.filename)[1]
    filename = f"{uuid.uuid4()}{extension}"

    try:
        # Upload video to S3
        s3.upload_fileobj(
            file.file,
            BUCKET_NAME,
            filename,
            ExtraArgs={"ContentType": file.content_type}
        )

        return {
            "message": "Video uploaded successfully!",
            "filename": filename,
            "bucket": BUCKET_NAME
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
