import spacy
import re

# Load spaCy's small English model once when the module is imported
nlp = spacy.load("en_core_web_sm")

# A practical, extendable list of common technical skills to detect.
# In a real product this might come from a database — for a portfolio project,
# a curated list like this is standard practice and totally fine to show in interviews.
SKILL_KEYWORDS = [
    "python", "java", "c++", "c", "javascript", "typescript", "sql", "r",
    "machine learning", "deep learning", "nlp", "natural language processing",
    "computer vision", "data analysis", "data visualization", "statistics",
    "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "keras",
    "streamlit", "flask", "fastapi", "django", "react", "node.js",
    "power bi", "tableau", "excel", "aws", "azure", "gcp", "docker",
    "kubernetes", "git", "github", "mysql", "postgresql", "mongodb",
    "rag", "llm", "chromadb", "spacy", "opencv", "hadoop", "spark"
]

def extract_skills(text: str) -> list[str]:
    """
    Scans resume text for known skill keywords.
    Case-insensitive, matches whole words/phrases only.
    """
    text_lower = text.lower()
    found_skills = []
    for skill in SKILL_KEYWORDS:
        # \b = word boundary, so "r" doesn't match inside "your"
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.append(skill)
    return sorted(set(found_skills))


def extract_education(text: str) -> list[str]:
    """
    Looks for common degree keywords and returns the sentences containing them.
    """
    degree_keywords = [
        "b.tech", "btech", "bachelor", "b.sc", "bsc", "m.tech", "mtech",
        "master", "m.sc", "msc", "phd", "diploma", "12th", "10th", "hsc", "ssc"
    ]
    doc = nlp(text)
    education_lines = []
    for sent in doc.sents:
        sent_lower = sent.text.lower()
        if any(keyword in sent_lower for keyword in degree_keywords):
            education_lines.append(sent.text.strip())
    return education_lines


def extract_experience_years(text: str) -> str:
    """
    Tries to find a stated number of years of experience (e.g. '2 years of experience').
    Returns the matched phrase, or 'Not specified' if none found.
    """
    pattern = r'(\d+\.?\d*)\+?\s*(years?|yrs?)\s*(of)?\s*experience'
    match = re.search(pattern, text.lower())
    if match:
        return match.group(0)
    return "Not specified"


def extract_organizations(text: str) -> list[str]:
    """
    Uses spaCy's Named Entity Recognition (NER) to find organization names
    (companies, universities) mentioned in the resume.
    """
    doc = nlp(text)
    orgs = [ent.text for ent in doc.ents if ent.label_ == "ORG"]
    return sorted(set(orgs))