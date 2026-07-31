import streamlit as st
from utils.extractor import extract_text_from_pdf
from utils.matcher import calculate_match_score, find_missing_keywords
from utils.parser import SKILL_KEYWORDS
from utils.matcher import calculate_match_score, find_missing_keywords, get_skill_priority
from utils.feedback import generate_ai_feedback
from utils.report import generate_pdf_report

st.set_page_config(page_title="ResumeIQ — AI Resume Analyzer", page_icon="📄", layout="wide")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    .stApp {
        background: linear-gradient(180deg, #0f0f17 0%, #14141f 100%);
        color: #e8e8f0;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .hero-banner {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 50%, #ec4899 100%);
        padding: 44px 40px;
        border-radius: 20px;
        margin-bottom: 28px;
        box-shadow: 0 20px 40px rgba(99, 102, 241, 0.25);
    }
    .hero-title { font-size: 36px; font-weight: 800; color: white; margin: 0; }
    .hero-subtitle { font-size: 16px; color: rgba(255,255,255,0.9); margin-top: 8px; }

    .glass-card {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
    }

    .skill-badge {
        display: inline-block;
        background: rgba(99,102,241,0.15);
        border: 1px solid rgba(99,102,241,0.4);
        color: #a5b4fc;
        padding: 5px 14px;
        border-radius: 20px;
        font-size: 13px;
        font-weight: 600;
        margin: 4px 6px 4px 0;
    }
    .missing-badge {
        display: inline-block;
        background: rgba(239,68,68,0.12);
        border: 1px solid rgba(239,68,68,0.4);
        color: #fca5a5;
        padding: 5px 14px;
        border-radius: 20px;
        font-size: 13px;
        font-weight: 600;
        margin: 4px 6px 4px 0;
    }

    .score-circle {
        text-align: center;
        padding: 20px;
    }
    .score-number { font-size: 52px; font-weight: 800; }
    .score-label { font-size: 14px; color: #94a3b8; margin-top: -8px; }

    .priority-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 10px 16px;
        background: rgba(255,255,255,0.03);
        border-radius: 10px;
        margin-bottom: 8px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-banner">
    <div class="hero-title">📄 ResumeIQ</div>
    <div class="hero-subtitle">AI-powered resume analysis — get your match score, skill gaps, and personalized feedback in seconds.</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
col_a, col_b = st.columns(2)
with col_a:
    st.markdown("**📎 Upload your Resume**")
    resume_file = st.file_uploader("Resume (PDF)", type=["pdf"], label_visibility="collapsed")
with col_b:
    st.markdown("**💼 Paste Job Description**")
    jd_text = st.text_area("JD", height=180, label_visibility="collapsed", placeholder="Paste the full job description here...")
st.markdown('</div>', unsafe_allow_html=True)

from utils.parser import extract_skills, extract_education, extract_experience_years, extract_organizations

if resume_file and jd_text:
    resume_text = extract_text_from_pdf(resume_file)

    with st.spinner("Parsing resume..."):
        skills = extract_skills(resume_text)
        education = extract_education(resume_text)
        experience = extract_experience_years(resume_text)
        organizations = extract_organizations(resume_text)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 🧠 Extracted Resume Insights")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Skills Detected**")
        if skills:
            badges = "".join([f'<span class="skill-badge">{s}</span>' for s in skills])
            st.markdown(badges, unsafe_allow_html=True)
        else:
            st.write("No known skills detected")

        st.markdown("<br>**Experience**", unsafe_allow_html=True)
        st.write(experience)

    with col2:
        st.markdown("**Education**")
        for line in education:
            st.write("- " + line)

        st.markdown("<br>**Organizations Mentioned**", unsafe_allow_html=True)
        st.write(", ".join(organizations) if organizations else "None detected")
    st.markdown('</div>', unsafe_allow_html=True)
    match_score = calculate_match_score(resume_text, jd_text)
    missing_keywords = find_missing_keywords(resume_text, jd_text, SKILL_KEYWORDS)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 🎯 Resume ↔ Job Description Match")

    score_color = "#22c55e" if match_score >= 70 else "#eab308" if match_score >= 40 else "#ef4444"
    st.markdown(f"""
    <div class="score-circle">
        <div class="score-number" style="color:{score_color};">{match_score}%</div>
        <div class="score-label">Match Score</div>
    </div>
    """, unsafe_allow_html=True)
    st.progress(min(int(match_score), 100))

    if missing_keywords:
        st.markdown("<br>**⚠️ Skills mentioned in the JD but missing from your resume:**", unsafe_allow_html=True)
        badges = "".join([f'<span class="missing-badge">{s}</span>' for s in missing_keywords])
        st.markdown(badges, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("**🚀 Recommended Focus Order**")
        st.caption("Ranked by how strongly the job description emphasizes each skill.")

        priority_list = get_skill_priority(jd_text, missing_keywords)

        for i, item in enumerate(priority_list, start=1):
            if item["weight"] > 0.15:
                tag, color = "HIGH", "#ef4444"
            elif item["weight"] > 0.05:
                tag, color = "MEDIUM", "#eab308"
            else:
                tag, color = "LOW", "#22c55e"

            st.markdown(f"""
            <div class="priority-row">
                <span>{i}. <b>{item['skill'].title()}</b></span>
                <span style="color:{color}; font-weight:700; font-size:12px;">{tag}</span>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.success("No major skill gaps detected against known skill keywords!")

    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 🤖 AI-Powered Feedback")

    if "feedback" not in st.session_state:
        st.session_state.feedback = None

    if st.button("✨ Generate Detailed Feedback", use_container_width=True):
        with st.spinner("Analyzing your resume with AI..."):
            st.session_state.feedback = generate_ai_feedback(resume_text, jd_text, match_score, missing_keywords)

    if st.session_state.feedback:
        st.markdown(st.session_state.feedback)

        st.markdown("<br>", unsafe_allow_html=True)
        pdf_bytes = generate_pdf_report(
            match_score=match_score,
            skills=skills,
            missing_keywords=missing_keywords,
            education=education,
            experience=experience,
            feedback=st.session_state.feedback
        )
        st.download_button(
            label="📥 Download Full Report (PDF)",
            data=pdf_bytes,
            file_name="resume_analysis_report.pdf",
            mime="application/pdf",
            use_container_width=True
        )
    st.markdown('</div>', unsafe_allow_html=True)