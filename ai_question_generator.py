import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_questions(resume_text):

    prompt = f"""
You are an expert interview question generator.

Below is a candidate's resume.

-------------------------
{resume_text}
-------------------------

Tasks:
1. Identify the candidate's profession.
2. Identify experience level (Fresher/Experienced).
3. Generate exactly 5 interview questions.
4. Questions should be relevant to the candidate's skills.
5. Difficulty: Beginner to Intermediate.
6. Questions should not repeat.
7. Return ONLY valid JSON.

Format:

{{
    "profession":"...",
    "experience":"...",
    "questions":[
        "...",
        "...",
        "...",
        "...",
        "..."
    ]
}}
"""

    try:

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.5,
            max_tokens=700
        )

        text = response.choices[0].message.content.strip()

        if text.startswith("```"):
            text = text.replace("```json", "").replace("```", "").strip()

        return json.loads(text)

    except Exception as e:

        return {
            "profession": "Unknown",
            "experience": "Unknown",
            "questions": [
                f"Error generating questions: {e}"
            ]
        }