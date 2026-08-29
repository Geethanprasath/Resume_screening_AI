from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    ListFlowable,
    ListItem
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch


def generate_pdf_report(report_data, output_file):

    doc = SimpleDocTemplate(
        output_file,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER

    heading_style = styles["Heading2"]
    normal_style = styles["BodyText"]

    story = []

    # ======================================================
    # TITLE
    # ======================================================

    story.append(
        Paragraph(
            "CANDIDATE SCREENING REPORT",
            title_style
        )
    )

    story.append(Spacer(1, 20))


    # ======================================================
    # CANDIDATE SUMMARY
    # ======================================================

    story.append(
        Paragraph(
            "Candidate Summary",
            heading_style
        )
    )

    candidate = report_data.get(
        "candidate_summary",
        {}
    )

    story.append(
        Paragraph(
            f"<b>Name:</b> "
            f"{candidate.get('candidate_name', 'N/A')}",
            normal_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Email:</b> "
            f"{candidate.get('email', 'N/A')}",
            normal_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Phone:</b> "
            f"{candidate.get('phone_number', 'N/A')}",
            normal_style
        )
    )

    story.append(Spacer(1, 15))


    # ======================================================
    # EXTRACTED SKILLS
    # ======================================================

    story.append(
        Paragraph(
            "Extracted Skills",
            heading_style
        )
    )

    skills = report_data.get(
        "extracted_skills",
        []
    )

    skill_items = []

    for skill in skills:

        skill_items.append(
            ListItem(
                Paragraph(
                    str(skill),
                    normal_style
                )
            )
        )

    if skill_items:

        story.append(
            ListFlowable(
                skill_items,
                bulletType="bullet"
            )
        )

    else:

        story.append(
            Paragraph(
                "No skills detected.",
                normal_style
            )
        )

    story.append(Spacer(1, 15))


    # ======================================================
    # MATCH SCORE
    # ======================================================

    story.append(
        Paragraph(
            "Match Score",
            heading_style
        )
    )

    score = report_data.get(
        "match_score",
        0
    )

    story.append(
        Paragraph(
            f"<b>{score}%</b>",
            normal_style
        )
    )

    story.append(Spacer(1, 15))


    # ======================================================
    # SKILL GAP ANALYSIS
    # ======================================================

    story.append(
        Paragraph(
            "Skill Gap Analysis",
            heading_style
        )
    )

    skill_gap = report_data.get(
        "skill_gap_analysis",
        {}
    )


    # Matching skills

    story.append(
        Paragraph(
            "<b>Matching Skills</b>",
            normal_style
        )
    )

    matching = skill_gap.get(
        "matching_skills",
        []
    )

    for skill in matching:

        story.append(
            Paragraph(
                f"• {skill}",
                normal_style
            )
        )


    story.append(Spacer(1, 8))


    # Missing skills

    story.append(
        Paragraph(
            "<b>Missing Skills</b>",
            normal_style
        )
    )

    missing = skill_gap.get(
        "missing_skills",
        []
    )

    for skill in missing:

        story.append(
            Paragraph(
                f"• {skill}",
                normal_style
            )
        )


    story.append(Spacer(1, 8))


    # Additional skills

    story.append(
        Paragraph(
            "<b>Additional Skills</b>",
            normal_style
        )
    )

    additional = skill_gap.get(
        "additional_skills",
        []
    )

    for skill in additional:

        story.append(
            Paragraph(
                f"• {skill}",
                normal_style
            )
        )


    story.append(Spacer(1, 15))


    # ======================================================
    # INTERVIEW QUESTIONS
    # ======================================================

    story.append(
        Paragraph(
            "Interview Questions",
            heading_style
        )
    )

    interview = report_data.get(
        "interview_questions",
        {}
    )


    # Technical

    technical = interview.get(
        "technical_questions",
        []
    )

    story.append(
        Paragraph(
            f"<b>Technical Questions: "
            f"{len(technical)}</b>",
            normal_style
        )
    )

    for index, item in enumerate(
        technical,
        start=1
    ):

        question = item.get(
            "question",
            ""
        )

        story.append(
            Paragraph(
                f"{index}. {question}",
                normal_style
            )
        )


    story.append(Spacer(1, 10))


    # Project

    project = interview.get(
        "project_questions",
        []
    )

    story.append(
        Paragraph(
            f"<b>Project Questions: "
            f"{len(project)}</b>",
            normal_style
        )
    )

    for index, item in enumerate(
        project,
        start=1
    ):

        question = item.get(
            "question",
            ""
        )

        project_name = item.get(
            "project",
            "Project"
        )

        story.append(
            Paragraph(
                f"{index}. "
                f"<b>{project_name}:</b> "
                f"{question}",
                normal_style
            )
        )


    story.append(Spacer(1, 10))


    # Scenario

    scenario = interview.get(
        "scenario_questions",
        []
    )

    story.append(
        Paragraph(
            f"<b>Scenario Questions: "
            f"{len(scenario)}</b>",
            normal_style
        )
    )

    for index, item in enumerate(
        scenario,
        start=1
    ):

        question = item.get(
            "question",
            ""
        )

        story.append(
            Paragraph(
                f"{index}. {question}",
                normal_style
            )
        )


    story.append(Spacer(1, 10))


    # HR

    hr = interview.get(
        "hr_questions",
        []
    )

    story.append(
        Paragraph(
            f"<b>HR Questions: "
            f"{len(hr)}</b>",
            normal_style
        )
    )

    for index, item in enumerate(
        hr,
        start=1
    ):

        category = item.get(
            "category",
            "HR"
        )

        question = item.get(
            "question",
            ""
        )

        story.append(
            Paragraph(
                f"{index}. "
                f"<b>{category}:</b> "
                f"{question}",
                normal_style
            )
        )


    story.append(Spacer(1, 15))


    # ======================================================
    # HIRING RECOMMENDATION
    # ======================================================

    story.append(
        Paragraph(
            "Hiring Recommendation",
            heading_style
        )
    )

    recommendation = report_data.get(
        "hiring_recommendation",
        ""
    )

    story.append(
        Paragraph(
            recommendation,
            normal_style
        )
    )

    story.append(Spacer(1, 15))


    # ======================================================
    # EXPLANATION
    # ======================================================

    story.append(
        Paragraph(
            "AI Explanation",
            heading_style
        )
    )

    explanation = report_data.get(
        "explanation",
        ""
    )

    story.append(
        Paragraph(
            explanation,
            normal_style
        )
    )


    # ======================================================
    # BUILD PDF
    # ======================================================

    doc.build(story)

    return output_file