
import re


# Skills database
SKILLS = {
    "Python": ["python"],
    "Java": ["java"],
    "C++": ["c++"],
    "JavaScript": ["javascript", "js"],
    "SQL": ["sql"],
    "MySQL": ["mysql"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning"],
    "Artificial Intelligence": ["artificial intelligence"],
    "Generative AI": ["generative ai", "gen ai"],
    "Natural Language Processing": ["natural language processing", "nlp"],
    "Computer Vision": ["computer vision"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Matplotlib": ["matplotlib"],
    "Data Science": ["data science"],
    "Data Analysis": ["data analysis"],
    "Statistics": ["statistics"],
    "Data Structures": ["data structures", "dsa"],
    "Algorithms": ["algorithms"],
    "HTML": ["html"],
    "CSS": ["css"],
    "React": ["react"],
    "Node.js": ["node.js", "nodejs"],
    "Express.js": ["express.js", "express"],
    "MongoDB": ["mongodb"],
    "Git": ["git"],
    "GitHub": ["github"],
    "Docker": ["docker"],
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure"],
    "Power BI": ["power bi"],
    "Excel": ["excel", "ms excel"],
    "Tableau": ["tableau"],
    "LLM": ["llm", "large language model"],
    "Prompt Engineering": ["prompt engineering"],
    "RAG": ["rag", "retrieval augmented generation"],
    "REST API": ["rest api"],
    "Flask": ["flask"],
    "Django": ["django"],
    "Streamlit": ["streamlit"]
}


def contains_skill(text, keyword):

    pattern = (
        r"(?<![a-z0-9])"
        + re.escape(keyword.lower())
        + r"(?![a-z0-9])"
    )

    return re.search(pattern, text.lower()) is not None


def analyze_skill_gap(resume_text, job_description):

    resume_text = resume_text.lower()
    job_description = job_description.lower()

    required_skills = []
    matching_skills = []
    missing_skills = []

    # Find skills mentioned in job description
    for skill, keywords in SKILLS.items():

        found_in_job = any(
            contains_skill(job_description, keyword)
            for keyword in keywords
        )

        if found_in_job:

            required_skills.append(skill)

            # Check whether resume contains the skill
            found_in_resume = any(
                contains_skill(resume_text, keyword)
                for keyword in keywords
            )

            if found_in_resume:
                matching_skills.append(skill)

            else:
                missing_skills.append(skill)

    return matching_skills, missing_skills, required_skills
