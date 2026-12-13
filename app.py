
import streamlit as st

from utils.resume_parser import extract_resume_text
from utils.ai_analyzer import analyze_resume
from utils.similarity import calculate_match_score
from utils.skill_gap import analyze_skill_gap


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# ---------------- MAIN HEADING ----------------

st.title("🤖 AI Resume Analyzer")

st.subheader(
    "Analyze your resume and improve your job opportunities"
)

st.divider()


# ---------------- RESUME UPLOAD ----------------

resume = st.file_uploader(
    "Upload your resume (PDF)",
    type=["pdf"]
)


# ---------------- JOB DESCRIPTION ----------------

job_description = st.text_area(
    "Paste the job description here",
    height=200,
    placeholder="Paste the job description..."
)


# ---------------- ANALYZE BUTTON ----------------

if st.button("Analyze Resume", type="primary"):

    if resume is not None and job_description.strip():

        with st.spinner("Analyzing your resume using Gemini AI..."):

            try:

                # 1. Extract resume text
                resume_text = extract_resume_text(resume)

                if not resume_text or not resume_text.strip():

                    st.error("Could not extract text from this PDF.")

                else:

                    st.success("Resume uploaded and text extracted successfully!")

                    # Resume preview
                    with st.expander("View Extracted Resume Text"):
                        st.write(resume_text[:1500])

                    # 2. Calculate Resume Match Score
                    match_score = calculate_match_score(
                        resume_text,
                        job_description
                    )

                    st.divider()

                    st.header("📊 Resume Match Score")

                    st.metric(
                        label="Job Description Match",
                        value=f"{match_score}%"
                    )

                    st.progress(
                        max(0, min(100, int(match_score)))
                    )

                    # 3. Skill Gap Analysis
                    matching_skills, missing_skills, required_skills = analyze_skill_gap(
                        resume_text,
                        job_description
                    )

                    st.divider()

                    st.header("🎯 Skill Gap Analysis")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.metric(
                            "Required Skills",
                            len(required_skills)
                        )

                    with col2:
                        st.metric(
                            "Matching Skills",
                            len(matching_skills)
                        )

                    with col3:
                        st.metric(
                            "Missing Skills",
                            len(missing_skills)
                        )

                    # Matching Skills
                    st.subheader("✅ Matching Skills")

                    if matching_skills:
                        st.write(", ".join(matching_skills))
                    else:
                        st.info("No matching skills found.")

                    # Missing Skills
                    st.subheader("❌ Missing Skills")

                    if missing_skills:
                        st.write(", ".join(missing_skills))
                    else:
                        st.success(
                            "All identified required skills are present!"
                        )

                    # 4. Skill Coverage Percentage
                    st.divider()

                    st.header("📈 Skill Coverage Percentage")

                    if required_skills:

                        skill_coverage = (
                            len(matching_skills) /
                            len(required_skills)
                        ) * 100

                        st.metric(
                            label="Your Skill Coverage",
                            value=f"{skill_coverage:.2f}%"
                        )

                        st.progress(
                            int(skill_coverage)
                        )

                        st.write(
                            f"You have {len(matching_skills)} matching skills "
                            f"out of {len(required_skills)} required skills."
                        )

                    else:

                        skill_coverage = 0

                        st.warning(
                            "No required skills were identified "
                            "in the job description."
                        )

                    # 5. Candidate Recommendation
                    st.divider()

                    st.header("🏆 Candidate Recommendation")

                    if skill_coverage >= 80:

                        st.success(
                            "🌟 Strong Match - Your skills closely match "
                            "the job requirements!"
                        )

                    elif skill_coverage >= 60:

                        st.success(
                            "👍 Good Match - You have a good number "
                            "of required skills."
                        )

                    elif skill_coverage >= 40:

                        st.warning(
                            "⚡ Moderate Match - Improve your missing skills "
                            "to increase your chances."
                        )

                    else:

                        st.error(
                            "📚 Low Match - Focus on learning "
                            "the required skills."
                        )

                    # 6. Gemini AI Resume Analysis
                    st.divider()

                    st.header("🤖 Gemini AI Resume Analysis")

                    result = analyze_resume(
                        resume_text,
                        job_description
                    )

                    st.markdown(result)

                    # Completion message
                    st.divider()

                    st.success(
                        "🎉 Resume analysis completed successfully!"
                    )

            except Exception as e:

                st.error(
                    f"Something went wrong: {e}"
                )

    else:

        st.warning(
            "Please upload your resume and enter a job description."
        )


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "AI Resume Analyzer | Built with Python, Streamlit and Gemini AI"
)
