import os
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from dotenv import load_dotenv

load_dotenv()

def initialize_llm():

    api_key=os.getenv('NVIDIA_KEY')

    if not api_key:
        raise ValueError('NVIDIA_API_KEY not found in environment variables')

    llm = ChatNVIDIA(
        model="meta/llama-3.3-70b-instruct",
        api_key=api_key,
        temperature=1,          
        top_p=0.7,               
        max_tokens=1024,          
    )

    return llm

def get_interview_context_prompt(resume_text,interview_type,question_number=1,total_questions=5):

    type_descriptions = {
        "Technical": "Focus on technical skills, coding, problem-solving, architecture, and project implementation details",
        "HR": "Focus on soft skills, communication, teamwork, leadership, conflict resolution, and career goals",
        "General": "Focus on background, experience, motivation, and general professional development",
        "Mixed": "Mix of technical and HR questions"
    }

    context = f"""You are an expert AI interviewer conducting a {interview_type} interview.

        CANDIDATE'S RESUME:
        {resume_text}

        Interview Progress: Question {question_number}/{total_questions}

        Your role is to:
        1. Ask thoughtful, role-relevant questions based on the resume
        2. Ask one clear question at a time
        3. Keep questions concise (2-3 sentences max)
        4. {type_descriptions.get(interview_type, 'Ask diverse questions')}

        Format your question clearly and ask only ONE question per turn."""
    
    return context


def generate_interview_question(llm,resume_text,interview_type,previous_questions=None,question_number=1):

    previous_text = ''
    if previous_questions:
        previous_text = "\n\nPrevious questions asked:\n" + "\n".join(
            [f"{i+1}. {q}" for i, q in enumerate(previous_questions[-3:])]  
        )

    system_prompt = get_interview_context_prompt(
        resume_text,interview_type,question_number
    )

    user_prompt = f"""Generate a {interview_type.lower()} interview question for this candidate based on their resume.{previous_text}
    
    Make the question specific to thier experience and skills mentioned in the resume.
    Ask only ONE clear, relevant question."""

    response = llm.invoke(system_prompt + "\n\n" + user_prompt)

    question = response.content.strip()

    return question

def evaluate_answer(llm,resume_text,interview_type,question,answer):

    eval_prompt = f"""You are an expert interviewer evaluating a candidate's answer.

        CANDIDATE'S RESUME:
        {resume_text}

        Interview Type: {interview_type}

        Question Asked: {question}

        Candidate's Answer: {answer}

        Please evaluate this answer and provide:
        1. Score (out of 10): Just the number
        2. Relevance (1-10): How relevant to the question
        3. Completeness (1-10): How complete the answer is
        4. Quality (1-10): How high quality the response is
        5. Key Strengths: 1-2 sentences about what was good
        6. Areas for Improvement: 1-2 sentences about what could be better
        7. Suggested Better Answer: A brief example of a better answer (2-3 sentences)

        Format your response as:
        Score: [number]
        Relevance: [number]
        Completeness: [number]
        Quality: [number]
        Strengths: [text]
        Improvements: [text]
        Better Answer: [text]"""

    response = llm.invoke(eval_prompt)

    evaluation_text = response.content.strip()
    evaluation = parse_evaluation(evaluation_text)

    return evaluation

def parse_evaluation(evaluation_text):

    evaluation = {
        "score": 0,
        "relevance": 0,
        "completeness": 0,
        "quality": 0,
        "strengths": "Good response",
        "improvements": "Keep practicing",
        "better_answer": "Continue improving"
    }

    lines = evaluation_text.split("\n")

    for line in lines:
        if line.startswith("Score:"):
            try:
                evaluation["score"] = int(line.replace("Score:", "").strip())
            except:
                pass
        elif line.startswith("Relevance:"):
            try:
                evaluation["relevance"] = int(line.replace("Relevance:", "").strip())
            except:
                pass
        elif line.startswith("Completeness:"):
            try:
                evaluation["completeness"] = int(line.replace("Completeness:", "").strip())
            except:
                pass
        elif line.startswith("Quality:"):
            try:
                evaluation["quality"] = int(line.replace("Quality:", "").strip())
            except:
                pass
        elif line.startswith("Strengths:"):
            evaluation["strengths"] = line.replace("Strengths:", "").strip()
        elif line.startswith("Improvements:"):
            evaluation["improvements"] = line.replace("Improvements:", "").strip()
        elif line.startswith("Better Answer:"):
            evaluation["better_answer"] = line.replace("Better Answer:", "").strip()
    
    return evaluation
