import streamlit as st
from utils.llm_utils import initialize_llm,generate_interview_question,evaluate_answer


def initialize_interview_session():

    if 'current_question' not in st.session_state:
        st.session_state.current_question = None
    if 'interview_answers' not in st.session_state:
        st.session_state.interview_answers = []
    if 'interview_feedback' not in st.session_state:
        st.session_state.interview_feedback = []
    if 'llm' not in st.session_state:
        st.session_state.llm = initialize_llm()
    if 'interview_started' not in st.session_state:
        st.session_state.interview_started = False


def get_next_question(interview_type,question_number):

    llm = st.session_state.llm
    resume = st.session_state.resume_text

    previous_questions = [q['question'] for q in st.session_state.interview_answers]

    question = generate_interview_question(
        llm = llm,
        resume_text=resume,
        interview_type=interview_type,
        previous_questions=previous_questions,
        question_number=question_number
    )

    return question

def evaluate_user_answer(interview_type,question,answer):

    llm = st.session_state.llm
    resume = st.session_state.resume_text

    evaluation = evaluate_answer(
        llm = llm,
        resume_text= resume,
        interview_type=interview_type,
        question=question,
        answer=answer
    )

    return evaluation

def save_question_answer(question,answer,evaluation):

    record = {
        "question": question,
        "answer": answer,
        "evaluation": evaluation
    }
    
    st.session_state.interview_answers.append(record)

def calculate_overall_score():

    if not st.session_state.interview_answers:
        return {
            "overall_score": 0,
            "average_relevance": 0,
            "average_completeness": 0,
            "average_quality": 0,
            "total_questions": 0
        }
    
    scores = [ans["evaluation"]["score"] for ans in st.session_state.interview_answers if ans["evaluation"]["score"] > 0]
    relevance = [ans["evaluation"]["relevance"] for ans in st.session_state.interview_answers if ans["evaluation"]["relevance"] > 0]
    completeness = [ans["evaluation"]["completeness"] for ans in st.session_state.interview_answers if ans["evaluation"]["completeness"] > 0]
    quality = [ans["evaluation"]["quality"] for ans in st.session_state.interview_answers if ans["evaluation"]["quality"] > 0]
    
    overall = {
        "overall_score": sum(scores) / len(scores) if scores else 0,
        "average_relevance": sum(relevance) / len(relevance) if relevance else 0,
        "average_completeness": sum(completeness) / len(completeness) if completeness else 0,
        "average_quality": sum(quality) / len(quality) if quality else 0,
        "total_questions": len(st.session_state.interview_answers)
    }
    
    return overall

def get_strengths_and_weaknesses():
    
    strengths_count = {}
    improvements_count = {}
    
    for ans in st.session_state.interview_answers:
       
        strengths = ans["evaluation"]["strengths"]
        improvements = ans["evaluation"]["improvements"]
        
        for word in strengths.lower().split():
            strengths_count[word] = strengths_count.get(word, 0) + 1
        
        for word in improvements.lower().split():
            improvements_count[word] = improvements_count.get(word, 0) + 1
    
    top_strengths = sorted(strengths_count.items(), key=lambda x: x[1], reverse=True)[:3]
    top_improvements = sorted(improvements_count.items(), key=lambda x: x[1], reverse=True)[:3]
    
    return {
        "strengths": [word for word, count in top_strengths],
        "improvements": [word for word, count in top_improvements]
    }


def get_performance_summary():
    
    overall_stats = calculate_overall_score()
    str_weak = get_strengths_and_weaknesses()
    
    summary = {
        "stats": overall_stats,
        "strengths_words": str_weak["strengths"],
        "improvements_words": str_weak["improvements"],
        "answers": st.session_state.interview_answers
    }
    
    return summary


def get_score_color(score):
    
    if score >= 8:
        return "🟢 Excellent" 
    elif score >= 6:
        return "🟡 Good" 
    elif score >= 4:
        return "🟠 Average"  
    else:
        return "🔴 Needs Improvement"  


def format_score_for_display(score):
    
    score = round(score, 2)
    color = get_score_color(score)
    return f"{color} ({score}/10)"

