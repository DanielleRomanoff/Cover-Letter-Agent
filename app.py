import streamlit as st

from utils.ats_optimizer import inject_keywords, score_alignment
from cover_letter_agent.parser.jd_parser import extract_keywords
from cover_letter_agent.parser.resume_parser import extract_experience
from cover_letter_agent.matcher.semantic_matcher import match_resume_to_jd
from cover_letter_agent.composer.letter_writer import generate_letter
from cover_letter_agent.composer.tone_modulator import select_template
from cover_letter_agent.utils.ats_optimizer import inject_keywords, score_alignment

st.title("Tailored Cover Letter Agent")

jd_input = st.text_area("Paste Job Description")
resume_input = st.text_area("Paste Resume Text")
tone = st.selectbox("Select Tone", ["executive", "visionary", "collaborative"])

if st.button("Generate Cover Letter"):
    jd_keywords = extract_keywords(jd_input)
    resume_data = extract_experience(resume_input)
    alignment_score = match_resume_to_jd(resume_data["skills"], jd_keywords)
    
    template_path = select_template(tone)
    letter = generate_letter({
        "hiring_manager": "Hiring Team",
        "role_title": jd_keywords[0],
        "company_name": "Company X",
        "experience_summary": ", ".join(resume_data["titles"]),
        "achievement_1": "Led enterprise ML deployment at scale",
        "achievement_2": "Built cross-functional teams for data innovation",
        "achievement_3": "Delivered stakeholder-ready dashboards with impact",
        "company_mission": "your commitment to transforming healthcare through AI"
    }, template_path)
    
    optimized_letter = inject_keywords(letter, jd_keywords)
    ats_score = score_alignment(optimized_letter, jd_keywords)
    
    st.markdown("### Generated Cover Letter")
    st.text_area("Cover Letter", value=optimized_letter, height=350)
    st.markdown(f"**ATS Alignment Score:** {round(ats_score * 100)}%")
