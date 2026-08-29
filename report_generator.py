import json
import os


def generate_report():

    # Load resume analysis
    with open(
        "output/resume_analysis.json",
        "r",
        encoding="utf-8"
    ) as file:
        resume_data = json.load(file)

    # Load final screening analysis
    with open(
        "output/final_analysis.json",
        "r",
        encoding="utf-8"
    ) as file:
        final_data = json.load(file)

    # Load interview questions
    with open(
        "output/interview_questions.json",
        "r",
        encoding="utf-8"
    ) as file:
        interview_data = json.load(file)

    # Create complete report
    report = {

        "candidate_summary": {
            "candidate_name": resume_data.get(
                "candidate_name", ""
            ),
            "email": resume_data.get(
                "email", ""
            ),
            "phone_number": resume_data.get(
                "phone_number", ""
            ),
            "education": resume_data.get(
                "education", []
            ),
            "experience": resume_data.get(
                "experience", []
            ),
            "projects": resume_data.get(
                "projects", []
            ),
            "certifications": resume_data.get(
                "certifications", []
            )
        },

        "extracted_skills": resume_data.get(
            "skills", []
        ),

        "match_score": final_data.get(
            "match_score", 0
        ),

        "skill_gap_analysis": {
            "matching_skills": final_data.get(
                "matching_skills", []
            ),
            "missing_skills": final_data.get(
                "missing_skills", []
            ),
            "additional_skills": final_data.get(
                "additional_skills", []
            )
        },

        "interview_questions": interview_data,

        "hiring_recommendation": {
            "explanation": final_data.get(
                "explanation", ""
            ),
            "recommendation": final_data.get(
                "recommendation", ""
            )
        }
    }

    return report


def save_report(report):

    os.makedirs(
        "output",
        exist_ok=True
    )

    output_file = "output/candidate_report.json"

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    return output_file