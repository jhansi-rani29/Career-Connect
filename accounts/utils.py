import pymupdf
import re

def match_resume_skills(resume_path, required_skills):
    
    document = pymupdf.open(resume_path)

    resume_text = ""

    for page in document:
        resume_text += page.get_text()

    document.close()

    resume_text = resume_text.lower()
    
    skills_list = [
    'Python', 'Django', 'SQL', 'PostgreSQL',
    'Java', 'HTML', 'CSS', 'JavaScript', 'Bootstrap',
    'GenAI', 'LLM', 'RAG', 'Agentic AI',
    'ChromaDB', 'LangChain', 'Embeddings'
]

    matched_skill = []

    for skill in skills_list:
        if skill.lower() in resume_text.lower():
            matched_skill.append(skill)

    # Convert required skills into a list
    required_skills = [
    skill.strip()
    for skill in required_skills.split(',')
    if skill.strip()
]

# Match required skills directly with resume text
    matched_skills = []
    missing_skill = []

    resume_text_lower = resume_text.lower()

    for skill in required_skills:
        if skill.lower() in resume_text_lower:
            matched_skills.append(skill)
        else:
            missing_skill.append(skill)

# Calculate match count
    match_count = len(matched_skills)

# Calculate match percentage
    match_percentage = (
    (match_count / len(required_skills)) * 100
    if required_skills else 0
)

    return matched_skills, missing_skill, match_count, match_percentage