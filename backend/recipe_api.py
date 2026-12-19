from fastapi.responses import FileResponse
from pathlib import Path

from pathlib import Path
import json

from fastapi import FastAPI
from pydantic import BaseModel
from backend.recipe_extractor import extract_recipe

app = FastAPI(title="Andaaz Se Recipe API")


class TranscriptRequest(BaseModel):
    transcript: str


@app.get("/")
def home():
    return {"message": "Andaaz Se Recipe API is running!"}


# Existing endpoint — keep the frontend compatible
@app.post("/extract-recipe")
def extract(request: TranscriptRequest):
    recipe = extract_recipe(request.transcript)
    return recipe


# New endpoint — extracts a recipe from timestamped Whisper segments
@app.get("/extract-from-saved-transcript")
def extract_from_saved_transcript():

    file_path = Path("sample_data/transcript_segments.json")

    with open(file_path, "r", encoding="utf-8") as file:
        segments = json.load(file)

    all_ingredients = {}
    all_steps = []

    for segment in segments:

        text = segment["text"]
        start = segment["start"]
        end = segment["end"]

        recipe_part = extract_recipe(text)

        # Collect unique ingredients
        for ingredient in recipe_part.get("ingredients", []):

            name = ingredient["name"]

            if name not in all_ingredients:
                all_ingredients[name] = ingredient

        # Attach the original video timestamps to each step
        for step in recipe_part.get("steps", []):

            step["timestamp"] = {
                "start": start,
                "end": end
            }

            all_steps.append(step)

    result = {
        "recipe_name": "Kimchi Recipe",
        "language": "Hindi",
        "ingredients": list(all_ingredients.values()),
        "steps": all_steps
    }

    return result

@app.get("/video")
def get_video():

    video_path = Path(
        "sample_data/vidssave.com Kimchi Recipe __ How to make kimchi __ Kimchi Hindi recipe 144P.mp4"
    )

    return FileResponse(
        path=video_path,
        media_type="video/mp4"
    )

