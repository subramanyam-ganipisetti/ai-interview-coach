import os
import json
import re

from groq import Groq
from dotenv import load_dotenv


load_dotenv()


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)



def clean_json(text):

    text = text.strip()

    if text.startswith("```"):

        text = (
            text
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )


    match = re.search(
        r"\{.*\}",
        text,
        re.DOTALL
    )


    if match:

        return match.group()

    return text



def evaluate_interview(
        questions,
        answers
):


    interview_data = ""


    for i in range(len(questions)):

        interview_data += f"""

Question {i+1}:
{questions[i]}


Candidate Answer:
{answers[i]}

----------------------

"""



    prompt = f"""

You are an expert technical interviewer.

Evaluate this complete interview.

{interview_data}


Give evaluation in JSON only.

Format:

{{
"overall_score":0,
"technical_score":0,
"communication_score":0,

"strengths":[
""
],

"weaknesses":[
""
],

"feedback":"",

"improvement_tips":[
""
],

"final_message":""
}}

Rules:

Score should be between 0-10.

Be realistic.

"""



    try:


        response = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[

                {
                    "role":"system",
                    "content":
                    "Return only valid JSON."
                },

                {
                    "role":"user",
                    "content":prompt
                }

            ],

            temperature=0.3,

            max_tokens=1200

        )


        result = response.choices[0].message.content


        result = clean_json(result)


        return json.loads(result)



    except Exception as e:


        return {

            "overall_score":0,

            "technical_score":0,

            "communication_score":0,

            "strengths":[],

            "weaknesses":[],

            "feedback":
            f"Evaluation failed: {e}",

            "improvement_tips":[],

            "final_message":"Try again"

        }