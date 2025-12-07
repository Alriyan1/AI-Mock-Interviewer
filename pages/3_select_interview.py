import streamlit as st
from utils.interview_logic import initialize_interview_session

st.set_page_config(page_title='Select Interview',page_icon='🎯')

if not st.session_state.resume_text:
    st.error("❌ No resume found! Please upload a resume first.")
    if st.button("📄 Go to Upload Resume"):
        st.switch_page("pages/2_upload_resume.py")
    st.stop()

st.title("🎯 Select Interview Type")

st.markdown(f"""
Great! I've analyzed your resume: **{st.session_state.resume_name}**

Now, let's choose the type of interview you'd like to practice. Each type focuses on different aspects:
""")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### 🔧 Technical Interview
    - Focus: Coding, problem-solving, technical architecture
    - Best for: Software engineers, developers, technical roles
    - Topics: Languages, frameworks, databases, systems design
    """)
    if st.button("Choose Technical", key="technical", use_container_width=True):
        st.session_state.interview_type = "Technical"
        st.session_state.interview_started = True
        initialize_interview_session()
        st.switch_page("pages/4_interview.py")

with col2:
    st.markdown("""
    ### 👥 HR Interview
    - Focus: Soft skills, teamwork, communication, growth
    - Best for: Managers, team leads, customer-facing roles
    - Topics: Conflicts, leadership, communication, motivation
    """)
    if st.button("Choose HR", key="hr", use_container_width=True):
        st.session_state.interview_type = "HR"
        st.session_state.interview_started = True
        initialize_interview_session()
        st.switch_page("pages/4_interview.py")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### 📚 General Interview
    - Focus: Background, experience, motivation, career goals
    - Best for: Entry-level, freshers, career changers
    - Topics: Why you, background, learning, goals
    """)
    if st.button("Choose General", key="general", use_container_width=True):
        st.session_state.interview_type = "General"
        st.session_state.interview_started = True
        initialize_interview_session()
        st.switch_page("pages/4_interview.py")

with col2:
    st.markdown("""
    ### 🎪 Mixed Interview
    - Focus: Combination of all types
    - Best for: Comprehensive practice
    - Topics: Technical + HR + General questions
    """)
    if st.button("Choose Mixed", key="mixed", use_container_width=True):
        st.session_state.interview_type = "Mixed"
        st.session_state.interview_started = True
        initialize_interview_session()
        st.switch_page("pages/4_interview.py")

st.markdown("---")

if st.button("🏠 Back to Home", use_container_width=True):
    st.switch_page("app.py")

st.markdown("""
---
**Interview Features:**
- ✅ 5 questions based on your resume
- ✅ Real-time feedback and scoring
- ✅ Detailed suggestions for improvement
- ✅ Score breakdown (Relevance, Completeness, Quality)
""")