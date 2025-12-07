import streamlit as st
from utils.resume_parser import extract_text_from_pdf,summarize_resume

st.set_page_config(page_title='Upload Resume',page_icon='📄')

st.title('📄 Upload Your Resume')

st.markdown("""
Welcome! Please upload your resume in PDF format.
I'll analyze it ot understand your skills and experience for a personalized interview.
""")

uploaded_file = st.file_uploader(
    'Choose a PDF file',
    type = 'pdf',
    help = 'Upload your resume in PDF format'
)

if uploaded_file is not None:

    col1, col2 = st.columns([2,1])
    with col1:
        st.success(f"✅ File uploaded: {uploaded_file.name}")
    with col2:
        st.info(f"Size: {uploaded_file.size / 1024:.1f} KB")

    #st.info('🔄 Processing your resume...')

    try:
        resume_text = extract_text_from_pdf(uploaded_file)

        summary = summarize_resume(resume_text)

        st.session_state.resume_text = resume_text
        st.session_state.resume_name = uploaded_file.name

        st.success('✅ Resume processed successfully!')

        #st.markdown('---')
        # st.subheader("📊 Resume Summary")

        # col1, col2 = st.columns(2)
        
        # with col1:
        #     st.markdown("#### 🛠️ Skills Found")
        #     if summary["skills"]:
        #         for skill in summary["skills"][:8]:
        #             st.write(f"• {skill}")
        #     else:
        #         st.info("No specific skills found!")
        
        # with col2:
        #     st.markdown("#### 📈 Experience")
        #     st.write(f"**{summary['experience']}**")
        #     st.write(f"Total resume text: {summary['text_length']} characters")
        
        # st.markdown("---")
        # st.markdown("#### 🚀 Projects Mentioned")
        # if summary["projects"]:
        #     for i, project in enumerate(summary["projects"], 1):
        #         st.write(f"{i}. {project}")
        # else:
        #     st.info("No specific projects found in resume")
        
        st.markdown("---")
        st.info("""
        ✅ **Resume Ready!**
        
        Next Steps:
        1. Click "Start Interview" on the home page
        2. Select your interview type (Technical, HR, General, or Mixed)
        3. Answer interview questions
        4. Get detailed feedback and scores
        """)

        col1, col2 = st.columns(2)
        with col1:
            if st.button("🏠 Back to Home", use_container_width=True):
                st.switch_page("app.py")
        
        with col2:
            
            if st.button("🎯 Start Interview", use_container_width=True):
                st.switch_page("pages/3_select_interview.py")
    
    except Exception as e:
        st.error(f"❌ Error processing resume: {str(e)}")
        st.warning("Please make sure the PDF is readable and try again.")

else:
    st.markdown("---")
    st.subheader("📋 What We'll Do With Your Resume")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        #### 1️⃣ Analyze
        - Extract skills
        - Identify projects
        - Understand experience
        """)
    
    with col2:
        st.markdown("""
        #### 2️⃣ Customize
        - Generate relevant questions
        - Tailor to your background
        - Focus on your strengths
        """)
    
    with col3:
        st.markdown("""
        #### 3️⃣ Assess
        - Score your answers
        - Provide feedback
        - Suggest improvements
        """)