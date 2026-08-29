from groq import Groq
from config import GROQ_API_KEY
import json


client = Groq(api_key=GROQ_API_KEY)


def analyze_resume(resume_text):

    prompt = f"""
You are a resume information extraction system.

Extract the following information from the resume:

1. Candidate Name
2. Email
3. Phone Number
4. Skills
5. Education
6. Experience
7. Projects
8. Certifications

IMPORTANT RULES:
- Do not invent information.
- Only use information present in the resume.
- Return ONLY valid JSON.
- Do not use markdown.
- Use an empty string if a single-value field is unavailable.
- Use an empty array if a list field is unavailable.

Return exactly this structure:

{{
    "candidate_name": "",
    "email": "",
    "phone_number": "",
    "skills": [],
    "education": [],
    "experience": [],
    "projects": [],
    "certifications": []
}}

Resume:
{resume_text}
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