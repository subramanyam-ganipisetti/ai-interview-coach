import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def evaluate_answer(question, answer):

    if answer.strip() == "":
        return {
            "score": 0,
            "strengths": "No strengths.",
            "weaknesses": "No answer provided.",
            "feedback": "Please answer the question.",
            "ideal_answer": "",
            "missing_concepts": []
        }

    prompt = f"""
You are an expert technical interviewer.

Question:
{question}

Candidate Answer:
{answer}

Evaluate the answer.

Return ONLY valid JSON.

{{
    "score":8,
    "strengths":"...",
    "weaknesses":"...",
    "feedback":"...",
    "ideal_answer":"...",
    "missing_concepts":[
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
            temperature=0.3,
            max_tokens=700
        )

        text = response.choices[0].message.content.strip()

        if text.startswith("```"):
            text = text.replace("```json", "").replace("```", "").strip()

        result = json.loads(text)

        result["score"] = max(
            0,
            min(10, int(result["score"]))
        )

        return result

    except Exception as e:

        return {
            "score": 0,
            "strengths": "",
            "weaknesses": "",
            "feedback": str(e),
            "ideal_answer": "",
            "missing_concepts": []
        }