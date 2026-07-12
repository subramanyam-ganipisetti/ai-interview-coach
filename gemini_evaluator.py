import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def evaluate_answer(question, answer):

    prompt = f"""
You are an expert technical interviewer.

Question:
{question}

Candidate Answer:
{answer}

Evaluate the answer.

Scoring Rules:
- 0 = Completely wrong or irrelevant answer.
- 2 = Very poor answer.
- 4 = Basic understanding.
- 6 = Average answer.
- 8 = Good answer.
- 10 = Excellent answer.

Also provide:
1. Strengths
2. Weaknesses
3. Overall feedback
4. Ideal interview answer
5. Missing concepts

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
            max_tokens=500
        )

        text = response.choices[0].message.content.strip()

        if text.startswith("```"):
            text = text.replace("```json", "").replace("```", "").strip()

        return json.loads(text)

    except Exception as e:

        return {
            "score": 0,
            "strengths": "",
            "weaknesses": "",
            "feedback": f"Error: {str(e)}",
            "ideal_answer": "",
            "missing_concepts": []
        }