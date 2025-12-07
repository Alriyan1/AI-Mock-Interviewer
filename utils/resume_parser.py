import pdfplumber
import re

def extract_text_from_pdf(pdf_file):

    try:
        with pdfplumber.open(pdf_file) as pdf:
            text = ""

            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text+=page_text+"\n"

        return text.strip()

    except Exception as e:
        raise Exception(f"Error extracting text from PDF: {str(e)}")

def extract_skills_from_resume(resume_text):

    common_skills = [
        "python", "java", "javascript", "c\\+\\+", "c#", "ruby", "go", "rust",
        "sql", "nosql", "mongodb", "postgresql", "mysql", "redis",
        "react", "vue", "angular", "django", "flask", "fastapi", "nodejs",
        "html", "css", "bootstrap", "tailwind",
        "git", "docker", "kubernetes", "aws", "azure", "gcp",
        "machine learning", "deep learning", "nlp", "computer vision",
        "tensorflow", "pytorch", "scikit-learn", "pandas", "numpy",
        "rest api", "graphql", "microservices",
        "agile", "scrum", "jira", "linux", "windows",
        "communication", "leadership", "teamwork", "problem solving"
    ]

    resume_lower = resume_text.lower()
    found_skills = []

    for skill in common_skills:
        pattern = r'\b' +skill+ r'\b'
        if re.search(pattern,resume_lower):
            found_skills.append(skill.title())

    return list(set(found_skills))

def extract_projects_from_resume(resume_text):

    project_keywords = ['project','work','Experience','work experience','built','developed','created','designed']

    lines = resume_text.split('\n')

    projects = []

    for line in lines:
        line_lower = line.lower()

        if any(keyword in line_lower for keyword in project_keywords):
            cleaned_line = line.strip()
            if cleaned_line and len(cleaned_line)>10:
                projects.append(cleaned_line)

    return projects


def extract_experience_years(resume_text):
    
    patterns = [
                r'(\d+)\+?\s*years?\s*of\s*experience',
                r'experience:\s*(\d+)\+?\s*years?',
                r'(\d+)\+?\s*years?\s*as\s*'
            ]
            
    for pattern in patterns:
        match = re.search(pattern, resume_text, re.IGNORECASE)
        if match:
            return match.group(1) + " years"
            
    return "Not specified"


def summarize_resume(resume_text):

    summary = {
        "skills": extract_skills_from_resume(resume_text),
        "projects": extract_projects_from_resume(resume_text),
        "experience": extract_experience_years(resume_text),
        "text_length": len(resume_text),
        "text_preview": resume_text[:500]  
    }

    return summary
