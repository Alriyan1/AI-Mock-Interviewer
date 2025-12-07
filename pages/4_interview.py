import streamlit as st
from utils.interview_logic import (
    initialize_interview_session,
    get_next_question,
    evaluate_user_answer,
    save_question_answer,
    calculate_overall_score
)

st.set_page_config(page_title='Interview',page_icon="🎤")

if not st.session_state.resume_text:
    st.error("❌ No resume found!")
    st.switch_page("app.py")
    st.stop()

if not st.session_state.interview_type:
    st.error("❌ No interview type selected!")
    st.switch_page("pages/3_select_interview.py")
    st.stop()

initialize_interview_session()

st.title(f"🎤 {st.session_state.interview_type} Interview")


total_questions = 5
questions_done = len(st.session_state.interview_answers)
current_q_number = questions_done+1

if current_q_number>total_questions:
    current_q_number=total_questions

st.progress(questions_done / total_questions, text=f"Question {current_q_number}/{total_questions}")

if questions_done>=total_questions:
    st.success("🎉 Interview Complete!")
    st.markdown('---')

    st.subheader("📊 Interview Results & Feedback")

    stats = calculate_overall_score()

    col1,col2,col3,col4 = st.columns(4)

    with col1:
        st.metric("Overall Score", f"{stats['overall_score']:.1f}/10")
    
    with col2:
        st.metric("Relevance", f"{stats['average_relevance']:.1f}/10")
    
    with col3:
        st.metric("Completeness", f"{stats['average_completeness']:.1f}/10")
    
    with col4:
        st.metric("Quality", f"{stats['average_quality']:.1f}/10")
    
    st.markdown("---")

    st.subheader("📝 Question-by-Question Feedback")

    for i,answer in enumerate(st.session_state.interview_answers,1):
        with st.expander(f"Question {i}",expanded=(i==1)):
            st.markdown(f"**Question:** {answer['question']}")
            
            st.markdown(f"**Your Answer:**")
            st.write(answer['answer'])
            
            st.markdown("---")

            eval_data = answer['evaluation']
            
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Score", f"{eval_data['score']}/10")
            with col2:
                st.metric("Relevance", f"{eval_data['relevance']}/10")
            with col3:
                st.metric("Completeness", f"{eval_data['completeness']}/10")
            with col4:
                st.metric("Quality", f"{eval_data['quality']}/10")
            
            st.markdown("**✨ Strengths (What you did well):**")
            st.write(eval_data['strengths'])
            
            st.markdown("**💡 Areas for Improvement:**")
            st.write(eval_data['improvements'])
            
            st.markdown("**📖 Better Answer Example:**")
            st.info(eval_data['better_answer'])
    
    st.markdown("---")

    st.subheader("🎯 Overall Suggestions for Next Interview")
    
    suggestions = []
    
    if stats['average_relevance'] < 7:
        suggestions.append("📌 **Listen carefully to questions** - Make sure your answers are directly relevant to what's being asked")
    
    if stats['average_completeness'] < 7:
        suggestions.append("📋 **Provide complete answers** - Include examples, details, and cover all aspects of the question")
    
    if stats['average_quality'] < 7:
        suggestions.append("✨ **Improve answer quality** - Add specific examples from your projects and use technical terminology accurately")
    
    if stats['overall_score'] < 6:
        suggestions.append("🔄 **Practice more** - Try the same interview type again to improve your score")
    
    if not suggestions:
        suggestions.append("🏆 **Great job!** - Your answers were well-structured and relevant. Keep practicing to maintain this level!")
    
    for suggestion in suggestions:
        st.info(suggestion)
    
    st.markdown("---")

    st.subheader("📍 What's Next?")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 Retake Interview (Same Type)", use_container_width=True, type="primary"):
            # Reset session state but keep interview type
            st.session_state.interview_answers = []
            st.session_state.interview_feedback = []
            st.session_state.current_question = None
            st.session_state.questions_answered = 0
            st.rerun()
    
    with col2:
        if st.button("🎯 Try Different Type", use_container_width=True):
            # Reset everything
            st.session_state.interview_type = None
            st.session_state.interview_answers = []
            st.session_state.interview_feedback = []
            st.session_state.current_question = None
            st.session_state.questions_answered = 0
            st.switch_page("pages/3_select_interview.py")
    
    with col3:
        if st.button("🏠 Exit to Home", use_container_width=True):
            # Reset everything
            st.session_state.interview_type = None
            st.session_state.interview_answers = []
            st.session_state.interview_feedback = []
            st.session_state.current_question = None
            st.session_state.questions_answered = 0
            st.switch_page("app.py")

else:
    st.markdown("---")

    if st.session_state.current_question is None:
        with st.spinner("🤖 Generating question..."):
            question = get_next_question(st.session_state.interview_type,current_q_number)
            st.session_state.current_question = question

    question = st.session_state.current_question

    st.markdown(f"""
    <div style="background-color: #000000; padding: 20px; border-radius: 10px;">
        <h3>{question}</h3>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")

    st.subheader(f"Your Answer (Question {current_q_number}/{total_questions})")
    
    user_answer = st.text_area(
        "Type your answer here...",
        height=150,
        placeholder="Provide a detailed answer based on your experience and skills...",
        label_visibility="collapsed",
    )
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        if st.button("📤 Submit Answer & Continue", use_container_width=True, type="primary"):
            if not user_answer.strip():
                st.error("❌ Please provide an answer before submitting!")
            else:
                with st.spinner("🔍 Evaluating your answer..."):

                    evaluation = evaluate_user_answer(
                        st.session_state.interview_type,
                        question,
                        user_answer
                    )
                    
                    save_question_answer(question, user_answer, evaluation)
                    
                    st.session_state.questions_answered += 1
                    
                    st.session_state.current_question = None
                    
                    st.success("✅ Answer submitted!")
                    st.balloons()
                    
                    st.markdown("---")
                    
                    if st.session_state.questions_answered < total_questions:
                        st.info(f"✨ **Good! Moving to Question {current_q_number + 1}/{total_questions}...**")
                        import time
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.success(f"🎉 **All {total_questions} questions answered! See your feedback below.**")
                        import time
                        time.sleep(1)
                        st.rerun()
    
    with col2:
        if st.button("⏸️ Pause", use_container_width=True):
            st.info("Interview paused. Your progress is saved.")