from groq import Groq
from config import GROQ_API_KEY
import json


client = Groq(api_key=GROQ_API_KEY)


def calculate_score(resume_skills, required_skills):

    resume_skills_lower = {
        skill.lower().strip()
        for skill in resume_skills
    }

    required_skills_lower = {
        skill.lower().strip()
        for skill in required_skills
    }

    matching_skills = [
        skill
        for skill in required_skills
        if skill.lower().strip() in resume_skills_lower
    ]

    missing_skills = [
        skill
        for skill in required_skills
        if skill.lower().strip() not in resume_skills_lower
    ]

    additional_skills = [
        skill
        for skill in resume_skills
        if skill.lower().strip() not in required_skills_lower
    ]

    if len(required_skills) > 0:
        match_score = round(
            (len(matching_skills) / len(required_skills)) * 100
        )
    else:
        match_score = 0

    return {
        "match_score": match_score,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "additional_skills": additional_skills
    }


def generate_score_explanation(
    match_score,
    matching_skills,
    missing_skills,
    additional_skills
):

    prompt = f"""
You are an AI recruitment assistant.

Analyze this resume-to-job-description matching result.

Match Score:
{match_score}%

Matching Skills:
{matching_skills}

Missing Skills:
{missing_skills}

Additional Skills:
{additional_skills}

Provide:

1. A short explanation of why the candidate received this score.
2. A short recommendation about the candidate's suitability.

IMPORTANT:
- Do not invent candidate information.
- Base the explanation only on the provided matching information.
- Return ONLY valid JSON.
- Do not use markdown.

Return exactly:

{{
    "explanation": "",
    "recommendation": ""
}}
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