import streamlit as st
import json
import os
import tempfile

from parser import extract_text_from_pdf
from resume_analyzer import analyze_resume
from jd_analyzer import analyze_job_description
from scorer import calculate_score, generate_score_explanation
from interview_generator import generate_interview_questions
from pdf_report import generate_pdf_report


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)


# ============================================================
# DEFAULT JOB DESCRIPTION
# ============================================================

DEFAULT_JOB_DESCRIPTION = """AI Engineer Intern

We are looking for an AI Engineer Intern with knowledge of Python,
Machine Learning, Natural Language Processing, Generative AI,
LangChain, RAG, FastAPI, SQL, Git, Docker, Kubernetes,
and Cloud Deployment.

Responsibilities:
- Develop AI and machine learning applications using Python.
- Build and maintain RAG-based applications.
- Work with LLMs and Generative AI technologies.
- Develop backend APIs using FastAPI.
- Work with SQL databases.
- Use Git and Docker for development and deployment.
- Learn and work with Kubernetes and cloud platforms.

Requirements:
- Python programming
- Machine Learning
- Natural Language Processing
- Generative AI
- LangChain
- RAG
- FastAPI
- SQL
- Git
- Docker
- Kubernetes
- Cloud Deployment
"""


# ============================================================
# SESSION STATE
# ============================================================

if "resume_data" not in st.session_state:
    st.session_state.resume_data = None

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "jd_text" not in st.session_state:
    st.session_state.jd_text = DEFAULT_JOB_DESCRIPTION

if "jd_data" not in st.session_state:
    st.session_state.jd_data = None

if "score_data" not in st.session_state:
    st.session_state.score_data = None

if "explanation_data" not in st.session_state:
    st.session_state.explanation_data = None

if "interview_data" not in st.session_state:
    st.session_state.interview_data = None

if "report_data" not in st.session_state:
    st.session_state.report_data = None


# ============================================================
# HEADER
# ============================================================

st.title("📄 AI Resume Screening System")

st.write(
    "Upload a candidate resume, analyze it against a job description, "
    "generate interview questions, and download the final screening report."
)

st.divider()


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.header("⚙️ System")

    st.success("AI Resume Screening System")

    st.write("### Pipeline")

    st.write("1. 📄 Resume Upload")
    st.write("2. 🔍 Resume Parsing")
    st.write("3. 🧠 Resume Analysis")
    st.write("4. 💼 Job Description")
    st.write("5. 📊 Skill Matching")
    st.write("6. 🎤 Interview Questions")
    st.write("7. 📑 Final Report")

    st.divider()

    if st.button(
        "🔄 Reset Application",
        use_container_width=True
    ):

        st.session_state.resume_data = None
        st.session_state.resume_text = ""
        st.session_state.jd_text = DEFAULT_JOB_DESCRIPTION
        st.session_state.jd_data = None
        st.session_state.score_data = None
        st.session_state.explanation_data = None
        st.session_state.interview_data = None
        st.session_state.report_data = None

        st.rerun()


# ============================================================
# RESUME UPLOAD
# ============================================================

st.header("1️⃣ Upload Resume")

uploaded_file = st.file_uploader(
    "Upload candidate resume",
    type=["pdf"],
    help="Only PDF resumes are supported."
)


if uploaded_file is not None:

    st.success(
        f"Resume uploaded: {uploaded_file.name}"
    )

    if st.button(
        "🔍 Analyze Resume",
        use_container_width=True
    ):

        try:

            with st.spinner(
                "Reading and analyzing resume..."
            ):

                # ------------------------------------------------
                # Save uploaded PDF temporarily
                # ------------------------------------------------

                temp_dir = tempfile.mkdtemp()

                temp_file = os.path.join(
                    temp_dir,
                    uploaded_file.name
                )

                with open(
                    temp_file,
                    "wb"
                ) as file:

                    file.write(
                        uploaded_file.getbuffer()
                    )


                # ------------------------------------------------
                # Extract PDF text
                # ------------------------------------------------

                resume_text = extract_text_from_pdf(
                    temp_file
                )

                st.session_state.resume_text = resume_text


                # ------------------------------------------------
                # Analyze resume
                # ------------------------------------------------

                resume_data = analyze_resume(
                    resume_text
                )

                st.session_state.resume_data = resume_data


            st.success(
                "Resume analyzed successfully!"
            )

        except Exception as e:

            st.error(
                f"Resume analysis failed: {str(e)}"
            )


# ============================================================
# DISPLAY RESUME DATA
# ============================================================

if st.session_state.resume_data:

    st.header("📋 Resume Information")

    resume_data = st.session_state.resume_data

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Candidate")

        st.write(
            f"**Name:** "
            f"{resume_data.get('candidate_name', 'N/A')}"
        )

        st.write(
            f"**Email:** "
            f"{resume_data.get('email', 'N/A')}"
        )

        st.write(
            f"**Phone:** "
            f"{resume_data.get('phone_number', 'N/A')}"
        )


    with col2:

        st.subheader("Education")

        education = resume_data.get(
            "education",
            []
        )

        for item in education:

            st.write(
                f"• {item}"
            )


    with st.expander(
        "🛠 View Extracted Skills"
    ):

        skills = resume_data.get(
            "skills",
            []
        )

        if skills:

            st.write(
                ", ".join(skills)
            )

        else:

            st.write(
                "No skills detected."
            )


# ============================================================
# JOB DESCRIPTION
# ============================================================

st.divider()

st.header("2️⃣ Job Description")

st.write(
    "A default AI Engineer Intern job description is provided below. "
    "You can edit it before running the screening."
)


# ------------------------------------------------------------
# Job Description Editor
# ------------------------------------------------------------

edited_jd = st.text_area(
    "Job Description",
    value=st.session_state.jd_text,
    height=400
)

st.session_state.jd_text = edited_jd


# ------------------------------------------------------------
# Save Job Description
# ------------------------------------------------------------

col1, col2 = st.columns(2)


with col1:

    if st.button(
        "💾 Save Job Description",
        use_container_width=True
    ):

        try:

            os.makedirs(
                "output",
                exist_ok=True
            )

            jd_file = (
                "output/job_description.txt"
            )

            with open(
                jd_file,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(
                    st.session_state.jd_text
                )

            st.success(
                "Job description saved successfully!"
            )

        except Exception as e:

            st.error(
                f"Could not save job description: {str(e)}"
            )


with col2:

    if st.button(
        "↩️ Restore Default JD",
        use_container_width=True
    ):

        st.session_state.jd_text = (
            DEFAULT_JOB_DESCRIPTION
        )

        st.rerun()


# ============================================================
# RUN SCREENING
# ============================================================

if st.session_state.resume_data:

    st.divider()

    st.header("3️⃣ Run Resume Screening")

    if st.button(
        "🚀 Start Screening",
        use_container_width=True
    ):

        try:

            # ------------------------------------------------
            # JOB DESCRIPTION ANALYSIS
            # ------------------------------------------------

            with st.spinner(
                "Analyzing job description..."
            ):

                jd_data = analyze_job_description(
                    st.session_state.jd_text
                )

                st.session_state.jd_data = jd_data


            # ------------------------------------------------
            # SAVE JD ANALYSIS
            # ------------------------------------------------

            os.makedirs(
                "output",
                exist_ok=True
            )

            with open(
                "output/jd_analysis.json",
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    jd_data,
                    file,
                    indent=4,
                    ensure_ascii=False
                )


            # ------------------------------------------------
            # SCORE
            # ------------------------------------------------

            with st.spinner(
                "Calculating skill match..."
            ):

                resume_skills = (
                    st.session_state.resume_data.get(
                        "skills",
                        []
                    )
                )

                required_skills = (
                    jd_data.get(
                        "required_skills",
                        []
                    )
                )

                score_data = calculate_score(
                    resume_skills,
                    required_skills
                )

                st.session_state.score_data = (
                    score_data
                )


            # ------------------------------------------------
            # AI EXPLANATION
            # ------------------------------------------------

            with st.spinner(
                "Generating AI explanation..."
            ):

                explanation_data = (
                    generate_score_explanation(
                        score_data["match_score"],
                        score_data["matching_skills"],
                        score_data["missing_skills"],
                        score_data["additional_skills"]
                    )
                )

                st.session_state.explanation_data = (
                    explanation_data
                )


            # ------------------------------------------------
            # INTERVIEW QUESTIONS
            # ------------------------------------------------

            with st.spinner(
                "Generating interview questions..."
            ):

                interview_data = (
                    generate_interview_questions(
                        st.session_state.resume_data
                    )
                )

                st.session_state.interview_data = (
                    interview_data
                )


            # ------------------------------------------------
            # SAVE INTERVIEW QUESTIONS
            # ------------------------------------------------

            with open(
                "output/interview_questions.json",
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    interview_data,
                    file,
                    indent=4,
                    ensure_ascii=False
                )


            # ------------------------------------------------
            # FINAL REPORT DATA
            # ------------------------------------------------

            report_data = {

                "candidate_summary": {
                    "candidate_name":
                        st.session_state.resume_data.get(
                            "candidate_name",
                            "N/A"
                        ),

                    "email":
                        st.session_state.resume_data.get(
                            "email",
                            "N/A"
                        ),

                    "phone_number":
                        st.session_state.resume_data.get(
                            "phone_number",
                            "N/A"
                        )
                },

                "extracted_skills":
                    resume_skills,

                "match_score":
                    score_data["match_score"],

                "skill_gap_analysis": {

                    "matching_skills":
                        score_data[
                            "matching_skills"
                        ],

                    "missing_skills":
                        score_data[
                            "missing_skills"
                        ],

                    "additional_skills":
                        score_data[
                            "additional_skills"
                        ]
                },

                "interview_questions":
                    interview_data,

                "hiring_recommendation":
                    explanation_data.get(
                        "recommendation",
                        ""
                    ),

                "explanation":
                    explanation_data.get(
                        "explanation",
                        ""
                    )
            }


            st.session_state.report_data = (
                report_data
            )


            # ------------------------------------------------
            # SAVE FINAL JSON REPORT
            # ------------------------------------------------

            with open(
                "output/candidate_report.json",
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    report_data,
                    file,
                    indent=4,
                    ensure_ascii=False
                )


            # ------------------------------------------------
            # SAVE FINAL ANALYSIS
            # ------------------------------------------------

            with open(
                "output/final_analysis.json",
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    report_data,
                    file,
                    indent=4,
                    ensure_ascii=False
                )


            st.success(
                "Screening completed successfully!"
            )


        except Exception as e:

            st.error(
                f"Screening failed: {str(e)}"
            )


# ============================================================
# SCREENING RESULT
# ============================================================

if st.session_state.score_data:

    st.divider()

    st.header("4️⃣ Screening Result")

    score_data = (
        st.session_state.score_data
    )

    score = score_data["match_score"]


    # --------------------------------------------------------
    # SCORE DISPLAY
    # --------------------------------------------------------

    st.subheader("🎯 Match Score")

    st.metric(
        label="Resume Match",
        value=f"{score}%"
    )

    st.progress(
        min(score, 100) / 100
    )


    # --------------------------------------------------------
    # SKILL MATCHING
    # --------------------------------------------------------

    col1, col2, col3 = st.columns(3)


    with col1:

        st.subheader("✅ Matching Skills")

        matching = score_data.get(
            "matching_skills",
            []
        )

        for skill in matching:

            st.write(
                f"✓ {skill}"
            )


    with col2:

        st.subheader("❌ Missing Skills")

        missing = score_data.get(
            "missing_skills",
            []
        )

        if missing:

            for skill in missing:

                st.write(
                    f"• {skill}"
                )

        else:

            st.success(
                "No missing skills!"
            )


    with col3:

        st.subheader("➕ Additional Skills")

        additional = score_data.get(
            "additional_skills",
            []
        )

        for skill in additional:

            st.write(
                f"+ {skill}"
            )


    # --------------------------------------------------------
    # AI EXPLANATION
    # --------------------------------------------------------

    if st.session_state.explanation_data:

        st.divider()

        st.subheader("🤖 AI Hiring Analysis")

        explanation = (
            st.session_state.explanation_data
        )

        st.info(
            explanation.get(
                "explanation",
                ""
            )
        )

        st.success(
            explanation.get(
                "recommendation",
                ""
            )
        )


# ============================================================
# INTERVIEW QUESTIONS
# ============================================================

if st.session_state.interview_data:

    st.divider()

    st.header("5️⃣ AI Interview Assistant")

    interview_data = (
        st.session_state.interview_data
    )


    # --------------------------------------------------------
    # TECHNICAL QUESTIONS
    # --------------------------------------------------------

    technical_questions = (
        interview_data.get(
            "technical_questions",
            []
        )
    )

    with st.expander(
        f"💻 Technical Questions "
        f"({len(technical_questions)})"
    ):

        for index, item in enumerate(
            technical_questions,
            start=1
        ):

            st.markdown(
                f"**Q{index}. "
                f"{item.get('question', '')}**"
            )

            points = item.get(
                "ideal_answer_points",
                []
            )

            if points:

                st.write(
                    "**Ideal Answer Points:**"
                )

                for point in points:

                    st.write(
                        f"• {point}"
                    )

            st.divider()


    # --------------------------------------------------------
    # PROJECT QUESTIONS
    # --------------------------------------------------------

    project_questions = (
        interview_data.get(
            "project_questions",
            []
        )
    )

    with st.expander(
        f"📁 Project Questions "
        f"({len(project_questions)})"
    ):

        for index, item in enumerate(
            project_questions,
            start=1
        ):

            project = item.get(
                "project",
                "Project"
            )

            question = item.get(
                "question",
                ""
            )

            st.markdown(
                f"**{index}. [{project}] "
                f"{question}**"
            )

            points = item.get(
                "ideal_answer_points",
                []
            )

            st.write(
                "**Ideal Answer Points:**"
            )

            for point in points:

                st.write(
                    f"• {point}"
                )

            st.divider()


    # --------------------------------------------------------
    # SCENARIO QUESTIONS
    # --------------------------------------------------------

    scenario_questions = (
        interview_data.get(
            "scenario_questions",
            []
        )
    )

    with st.expander(
        f"🧩 Scenario Questions "
        f"({len(scenario_questions)})"
    ):

        for index, item in enumerate(
            scenario_questions,
            start=1
        ):

            st.markdown(
                f"**Q{index}. "
                f"{item.get('question', '')}**"
            )

            points = item.get(
                "ideal_answer_points",
                []
            )

            st.write(
                "**Ideal Answer Points:**"
            )

            for point in points:

                st.write(
                    f"• {point}"
                )

            st.divider()


    # --------------------------------------------------------
    # HR QUESTIONS
    # --------------------------------------------------------

    hr_questions = (
        interview_data.get(
            "hr_questions",
            []
        )
    )

    with st.expander(
        f"👔 HR Questions "
        f"({len(hr_questions)})"
    ):

        for index, item in enumerate(
            hr_questions,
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

            st.markdown(
                f"**{index}. [{category}] "
                f"{question}**"
            )

            points = item.get(
                "ideal_answer_points",
                []
            )

            st.write(
                "**Ideal Answer Points:**"
            )

            for point in points:

                st.write(
                    f"• {point}"
                )

            st.divider()


# ============================================================
# FINAL REPORT
# ============================================================

if st.session_state.report_data:

    st.divider()

    st.header("6️⃣ Candidate Report")

    report_data = (
        st.session_state.report_data
    )


    # --------------------------------------------------------
    # CANDIDATE SUMMARY
    # --------------------------------------------------------

    st.subheader("👤 Candidate Summary")

    candidate = report_data[
        "candidate_summary"
    ]

    col1, col2, col3 = st.columns(3)

    with col1:

        st.write(
            f"**Name**  \n"
            f"{candidate.get('candidate_name', 'N/A')}"
        )

    with col2:

        st.write(
            f"**Email**  \n"
            f"{candidate.get('email', 'N/A')}"
        )

    with col3:

        st.write(
            f"**Phone**  \n"
            f"{candidate.get('phone_number', 'N/A')}"
        )


    # --------------------------------------------------------
    # REPORT SCORE
    # --------------------------------------------------------

    st.subheader("🎯 Match Score")

    st.metric(
        "Final Match Score",
        f"{report_data['match_score']}%"
    )


    # --------------------------------------------------------
    # REPORT SKILLS
    # --------------------------------------------------------

    st.subheader("🛠 Extracted Skills")

    skills = report_data[
        "extracted_skills"
    ]

    st.write(
        ", ".join(skills)
    )


    # --------------------------------------------------------
    # SKILL GAP
    # --------------------------------------------------------

    st.subheader("📊 Skill Gap Analysis")

    gap = report_data[
        "skill_gap_analysis"
    ]

    col1, col2 = st.columns(2)

    with col1:

        st.write("### ✅ Matching Skills")

        for skill in gap[
            "matching_skills"
        ]:

            st.write(
                f"✓ {skill}"
            )


    with col2:

        st.write("### ❌ Missing Skills")

        for skill in gap[
            "missing_skills"
        ]:

            st.write(
                f"• {skill}"
            )


    if gap["additional_skills"]:

        st.write(
            "### ➕ Additional Skills"
        )

        for skill in gap[
            "additional_skills"
        ]:

            st.write(
                f"+ {skill}"
            )


    # --------------------------------------------------------
    # HIRING RECOMMENDATION
    # --------------------------------------------------------

    st.subheader(
        "👔 Hiring Recommendation"
    )

    st.success(
        report_data[
            "hiring_recommendation"
        ]
    )


    # --------------------------------------------------------
    # AI EXPLANATION
    # --------------------------------------------------------

    st.subheader(
        "💡 AI Explanation"
    )

    st.info(
        report_data[
            "explanation"
        ]
    )


    # ========================================================
    # PDF DOWNLOAD
    # ========================================================

    st.subheader(
        "📥 Download Report"
    )

    pdf_path = (
        "output/candidate_screening_report.pdf"
    )


    try:

        generate_pdf_report(
            report_data,
            pdf_path
        )

        with open(
            pdf_path,
            "rb"
        ) as pdf_file:

            pdf_data = pdf_file.read()


        col1, col2 = st.columns(2)


        with col1:

            st.download_button(
                label="📄 Download Report as PDF",
                data=pdf_data,
                file_name="candidate_screening_report.pdf",
                mime="application/pdf",
                use_container_width=True
            )


        with col2:

            report_json = json.dumps(
                report_data,
                indent=4,
                ensure_ascii=False
            )

            st.download_button(
                label="⬇️ Download Report as JSON",
                data=report_json,
                file_name="candidate_report.json",
                mime="application/json",
                use_container_width=True
            )


    except Exception as e:

        st.error(
            f"PDF generation failed: {str(e)}"
        )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "AI Resume Screening System | "
    "Resume Analysis • JD Matching • "
    "Interview Assistant • PDF Reporting"
)