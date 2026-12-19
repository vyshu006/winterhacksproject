
import os
from dotenv import load_dotenv

# Load variables from the root .env file
load_dotenv()

# Read the API key without displaying it
api_key = os.getenv("OPENAI_API_KEY")

if api_key:
    print("OpenAI API key loaded successfully!")
else:
    print("API key not found. Check your .env file.")
