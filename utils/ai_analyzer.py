
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def analyze_resume(resume_text, job_description):

    prompt = f"""
    You are an expert resume analyzer.

    IMPORTANT:
    Analyze ONLY the resume provided below.
    Do not reuse information from previous analyses.
    Do not assume skills or experience that are not mentioned.

    RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {job_description}

    Provide a personalized analysis with these sections:

    1. Candidate Profile
    2. Resume Summary
    3. Skills Found in Resume
    4. Matching Skills
    5. Missing Skills
    6. Strengths
    7. Weaknesses
    8. Suggestions for Improvement

    Every section must be based on the actual resume.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
