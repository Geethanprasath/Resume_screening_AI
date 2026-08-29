from groq import Groq
from config import GROQ_API_KEY
from prompts import interview_prompt
import json


client = Groq(api_key=GROQ_API_KEY)


def generate_interview_questions(resume_data):

    prompt = interview_prompt(resume_data)

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        max_tokens=6000
    )

    result = response.choices[0].message.content.strip()

    # Remove markdown code fences if returned by the model
    if result.startswith("```json"):
        result = result[7:]

    elif result.startswith("```"):
        result = result[3:]

    if result.endswith("```"):
        result = result[:-3]

    result = result.strip()

    try:
        interview_data = json.loads(result)

    except json.JSONDecodeError:

        print("\nERROR: Groq returned invalid JSON.")
        print("\nRaw response:")
        print(result)

        raise

    return interview_data