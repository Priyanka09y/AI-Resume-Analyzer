from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_match_score(resume_text: str, jd_text: str) -> float:
    """
    Converts resume and job description into TF-IDF vectors,
    then computes cosine similarity between them.
    Returns a percentage score (0-100).
    """
    documents = [resume_text, jd_text]

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    # cosine_similarity returns a 2x2 matrix; [0][1] is the similarity
    # between document 0 (resume) and document 1 (job description)
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]

    return round(similarity * 100, 2)


def find_missing_keywords(resume_text: str, jd_text: str, skill_list: list[str]) -> list[str]:
    """
    Compares the job description against the resume to find
    important skill keywords present in the JD but missing from the resume.
    """
    resume_lower = resume_text.lower()
    jd_lower = jd_text.lower()

    missing = []
    for skill in skill_list:
        if skill in jd_lower and skill not in resume_lower:
            missing.append(skill)

    return sorted(set(missing))
def get_skill_priority(jd_text: str, missing_keywords: list[str]) -> list[dict]:
    """
    Ranks missing skills by how strongly the job description emphasizes them,
    using TF-IDF weight within the JD text. Supports multi-word skills
    (e.g. "machine learning") via n-grams.
    Returns a list of dicts sorted from highest to lowest priority.
    """
    if not missing_keywords:
        return []

    # ngram_range=(1,2) lets TF-IDF recognize two-word phrases like "data analysis"
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    tfidf_matrix = vectorizer.fit_transform([jd_text.lower()])
    feature_names = vectorizer.get_feature_names_out()
    scores = tfidf_matrix.toarray()[0]

    # Map each feature (word/phrase) to its TF-IDF weight in the JD
    weight_lookup = dict(zip(feature_names, scores))

    priority_list = []
    for skill in missing_keywords:
        weight = weight_lookup.get(skill, 0)
        priority_list.append({"skill": skill, "weight": round(float(weight), 4)})

    # Sort by weight descending — most JD-emphasized missing skills first
    priority_list.sort(key=lambda x: x["weight"], reverse=True)
    return priority_list