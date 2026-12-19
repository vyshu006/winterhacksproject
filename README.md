# Andaaz Se 🍲

### Turn cooking videos into easy-to-follow recipes with AI.

## 💡 About the Project

Andaaz Se is an AI-powered application that converts cooking videos into structured recipes. It aims to make cooking easier for beginners by extracting ingredients, preparation steps, and timestamps from spoken instructions.

## 🎯 Problem Statement

Cooking videos often contain lengthy explanations, making it difficult for viewers to identify ingredients, quantities, and individual preparation steps.

Andaaz Se aims to solve this by transforming video instructions into an organized recipe format.

## ✨ Features

- Upload cooking videos.
- Extract Hindi speech using Faster-Whisper.
- Generate timestamped transcripts.
- Identify ingredients and cooking actions.
- Convert transcripts into structured recipe JSON.
- Display ingredients and preparation steps through a web interface.

## 🛠️ Technology Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, FastAPI
- **Speech Recognition:** Faster-Whisper
- **Cloud Storage:** Amazon S3
- **Data Format:** JSON

## 🚀 How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/vyshu006/winterhacksproject.git
   cd winterhacksproject
   ```

2. Create and activate a Python virtual environment.

3. Install the required dependencies (once `requirements.txt` is added):

   ```bash
   pip install -r requirements.txt
   ```

4. Start the backend:

   ```bash
   python -m uvicorn backend.recipe_api:app --reload --port 8001
   ```

5. Open `frontend/index.html` in your browser.

## 🔮 Future Scope

- Improve ingredient and quantity extraction.
- Support multiple Indian languages.
- Add AI-powered recipe refinement.
- Improve visual ingredient recognition.
- Generate beginner-friendly cooking instructions.

## 👩‍💻 Built for Winter Hacks 2026

**Andaaz Se — Making cooking easier, one video at a time!**