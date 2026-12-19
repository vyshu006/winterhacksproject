
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

transcript = """
Sabse pehle ek kadhai mein thoda sa tel garam karenge.
Phir ek pyaaz daalenge aur use golden brown hone tak fry karenge.
Ab ek chammach adrak lahsun ka paste daalenge.
Uske baad thoda sa namak aur mirchi powder daalenge.
"""

prompt = f"""
You are an expert Indian cooking assistant.

Convert this Hindi cooking transcript into simple,
numbered recipe steps in English.

Important:
- Do not invent quantities.
- Preserve approximate quantities like "thoda sa".
- Keep the cooking actions clear.
- Include ingredients used in each step.

Transcript:
{transcript}
"""

response = client.responses.create(
    model="gpt-6-luna",
    input=prompt
)

print("\nAI GENERATED RECIPE:\n")
print(response.output_text)
