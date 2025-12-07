import streamlit as st
import os
from  dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title='AI Mock Interview',
    page_icon="🎤",
    layout='wide',
    initial_sidebar_state='expanded'
)

if 'resume_text' not in st.session_state:
    st.session_state.resume_text = None
if 'resume_name' not in st.session_state:
    st.session_state.resume_name = None
if 'interview_type' not in st.session_state:
    st.session_state.interview_type = None
if 'questions_answered' not in st.session_state:
    st.session_state.questions_answered = 0
if 'interview_data' not in st.session_state:
    st.session_state.interview_data = []

st.markdown("""
    <style>
    .main-title {
        text-align: center;
        color: #1f77b4;
        font-size: 2.5em;
        margin-bottom: 10px;
    }
    .subtitle {
        text-align: center;
        color: #666;
        font-size: 1.1em;
        margin-bottom: 30px;
    }
    .info-box {
        background-color: #e7f3ff;
        border-left: 5px solid #1f77b4;
        padding: 15px;
        border-radius: 5px;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🎤 AI Mock Interviewer</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Practice interviews with AI - Get real-time feedback based on your answers</div>',
    unsafe_allow_html=True
)


if not os.getenv('NVIDIA_KEY'):
    st.error('❌ NVIDIA_API_KEY not found in environment variables!')
    st.stop()

col1, col2, col3 = st.columns(3)

with col1:
    if st.session_state.resume_text:
        st.success(f"✅ Resume Uploaded: {st.session_state.resume_name}")
    else:
        st.warning("⏳ Resume: Not uploaded yet")

with col2:
    if st.session_state.interview_type:
        st.success(f"✅ Interview Type: {st.session_state.interview_type}")
    else:
        st.warning("⏳ Interview Type: Not selected")

with col3:
    if st.session_state.questions_answered > 0:
        st.info(f"📊 Questions Answered: {st.session_state.questions_answered}")
    else:
        st.info("📊 Questions Answered: 0")
st.markdown("---")
st.subheader("📍 Navigation")

col1, col2 = st.columns(2)

with col1:
    if st.button("📄 Upload Resume", use_container_width=True):
        st.switch_page("pages/2_upload_resume.py")

with col2:
    if st.session_state.resume_text:
        if st.button("🎯 Start Interview", use_container_width=True):
            st.switch_page("pages/3_select_interview.py")
    else:
        st.button("🎯 Start Interview (Upload resume first)", disabled=True, use_container_width=True)

# with col3:
#     if st.button("📝 View History", use_container_width=True):
#         st.info("Interview history feature coming soon!")

st.markdown("---")

st.markdown('<div class="info-box">', unsafe_allow_html=True)
st.markdown("""
### 🎯 How It Works

1. **Upload Your Resume** - Upload a PDF of your resume
2. **Choose Interview Type** - Select Technical, HR, General, or Mixed
3. **Answer Questions** - AI generates questions based on YOUR resume
4. **Get Feedback** - Receive detailed scoring and suggestions

### 💡 Features
- 🤖 AI-powered questions tailored to your skills
- 📈 Real-time scoring and feedback
- 🎓 Learn from detailed explanations
- 🔄 Unlimited practice sessions
""")
st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; color: #999; font-size: 0.9em; margin-top: 30px;">
    Built with ❤️ using Streamlit & NVIDIA LLM | AI Mock Interviewer.
    </div>
    """,
    unsafe_allow_html=True
)