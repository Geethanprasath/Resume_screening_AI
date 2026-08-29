from parser import extract_text_from_pdf
from resume_analyzer import analyze_resume
from jd_analyzer import analyze_job_description
from scorer import calculate_score, generate_score_explanation

import json
import os


# --------------------------------
# File Paths
# --------------------------------

resume_file = "uploads/sample_resume_ai_engineer.pdf"
jd_file = "job_description.txt"


# --------------------------------
# Step 1: Resume Parsing
# --------------------------------

print("\nReading resume...")

resume_text = extract_text_from_pdf(resume_file)

print("Resume text extracted successfully.")


# --------------------------------
# Step 2: Resume Analysis
# --------------------------------

print("\nAnalyzing resume...")

resume_data = analyze_resume(resume_text)

print("Resume analysis completed.")


# --------------------------------
# Step 3: Save Resume JSON
# --------------------------------

os.makedirs("output", exist_ok=True)

resume_output_file = "output/resume_analysis.json"

with open(
    resume_output_file,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        resume_data,
        file,
        indent=4,
        ensure_ascii=False
    )

print(f"Resume analysis saved to: {resume_output_file}")


# --------------------------------
# Step 4: Read Job Description
# --------------------------------

print("\nReading job description...")

with open(
    jd_file,
    "r",
    encoding="utf-8"
) as file:

    jd_text = file.read()

print("Job description loaded successfully.")


# --------------------------------
# Step 5: Analyze Job Description
# --------------------------------

print("\nAnalyzing job description...")

jd_data = analyze_job_description(jd_text)

print("Job description analysis completed.")


# --------------------------------
# Step 6: Save JD JSON
# --------------------------------

jd_output_file = "output/jd_analysis.json"

with open(
    jd_output_file,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        jd_data,
        file,
        indent=4,
        ensure_ascii=False
    )

print(f"JD analysis saved to: {jd_output_file}")


# --------------------------------
# Step 7: Calculate Match Score
# --------------------------------

print("\nCalculating match score...")

score_data = calculate_score(
    resume_data["skills"],
    jd_data["required_skills"]
)

print("Match score calculated.")


# --------------------------------
# Step 8: Generate Explanation
# --------------------------------

print("\nGenerating AI explanation...")

explanation_data = generate_score_explanation(
    score_data["match_score"],
    score_data["matching_skills"],
    score_data["missing_skills"],
    score_data["additional_skills"]
)

print("AI explanation generated.")


# --------------------------------
# Step 9: Combine Final Result
# --------------------------------

final_analysis = {
    "job_title": jd_data["job_title"],
    "match_score": score_data["match_score"],
    "matching_skills": score_data["matching_skills"],
    "missing_skills": score_data["missing_skills"],
    "additional_skills": score_data["additional_skills"],
    "explanation": explanation_data["explanation"],
    "recommendation": explanation_data["recommendation"]
}


# --------------------------------
# Step 10: Save Final Analysis
# --------------------------------

final_output_file = "output/final_analysis.json"

with open(
    final_output_file,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        final_analysis,
        file,
        indent=4,
        ensure_ascii=False
    )


# --------------------------------
# Step 11: Display Result
# --------------------------------

print("\n========================================")
print("       RESUME SCREENING RESULT")
print("========================================")

print(f"\nJob Title: {final_analysis['job_title']}")

print(f"\nMatch Score: {final_analysis['match_score']}%")

print("\nMatching Skills:")
for skill in final_analysis["matching_skills"]:
    print(f"- {skill}")

print("\nMissing Skills:")
for skill in final_analysis["missing_skills"]:
    print(f"- {skill}")

print("\nAdditional Skills:")
for skill in final_analysis["additional_skills"]:
    print(f"- {skill}")

print("\nExplanation:")
print(final_analysis["explanation"])

print("\nRecommendation:")
print(final_analysis["recommendation"])

print("\n========================================")
print(f"Final analysis saved to: {final_output_file}")
print("========================================")