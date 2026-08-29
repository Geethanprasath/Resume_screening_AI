from groq import Groq
from config import GROQ_API_KEY
import json


client = Groq(api_key=GROQ_API_KEY)


def analyze_job_description(jd_text):

    prompt = f"""
You are a Job Description information extraction system.

Read the Job Description carefully.

Extract:

1. Job Title
2. All technical skills explicitly mentioned in the Job Description

IMPORTANT RULES:
- Do not invent information.
- Copy the job title from the Job Description.
- Extract skills mentioned anywhere in the Job Description.
- Include skills from Responsibilities and Requirements.
- Remove duplicate skills.
- Return ONLY valid JSON.
- Do not use markdown.
- Do not add explanations.

Return exactly this structure:

{{
    "job_title": "",
    "required_skills": []
}}

Job Description:
{jd_text}
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    result = response.choices[0].message.content

    return json.loads(result)