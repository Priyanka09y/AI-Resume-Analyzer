import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generate_ai_feedback(resume_text: str, jd_text: str, match_score: float, missing_keywords: list[str]) -> str:
    """
    Sends resume + JD + our computed match score to Gemini and asks for
    qualitative, actionable feedback. The ML score/missing keywords are
    passed in as context so Gemini's feedback stays grounded in real data
    rather than guessing independently.
    """
    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
You are an expert technical resume reviewer and career coach.

RESUME TEXT:
{resume_text}

JOB DESCRIPTION:
{jd_text}

CONTEXT (already computed, do not recalculate):
- Match Score: {match_score}%
- Missing Skills (present in JD, absent from resume): {", ".join(missing_keywords) if missing_keywords else "None"}

Provide feedback in the following structure, using clear markdown headers:

### Strengths
2-3 bullet points on what this resume does well for this specific job.

### Areas to Improve
2-3 bullet points on weaknesses (weak phrasing, missing quantifiable results, formatting issues, etc.)

### Suggested Bullet Point Rewrites
Pick 2 existing resume bullet points and rewrite them to be stronger 
(more action-oriented, quantified, tailored to this JD). Show the original 
and the improved version for each.

### Quick Wins
2-3 short, specific, immediately actionable suggestions to improve the match score.

Keep the tone encouraging but honest. Be specific to THIS resume and THIS job description — 
avoid generic resume advice.
"""

    response = model.generate_content(prompt)
    return response.text