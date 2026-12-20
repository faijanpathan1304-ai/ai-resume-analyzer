import re
from collections import Counter
from typing import Iterable

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILL_KEYWORDS = [
    "python", "java", "c++", "javascript", "typescript", "sql", "postgresql",
    "mysql", "mongodb", "html", "css", "react", "next.js", "node.js",
    "fastapi", "flask", "django", "rest api", "git", "github", "docker",
    "kubernetes", "aws", "azure", "linux", "terraform", "jenkins",
    "machine learning", "deep learning", "natural language processing",
    "nlp", "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch",
    "data analysis", "power bi", "excel", "communication", "teamwork",
    "problem solving", "agile", "ci/cd", "testing"
]


def extract_skills(text: str, vocabulary: Iterable[str] = SKILL_KEYWORDS) -> list[str]:
    """Find known skills in text using case-insensitive, boundary-aware matching."""
    lowered = text.lower()
    found = []
    for skill in vocabulary:
        pattern = r"(?<![a-z0-9])" + re.escape(skill.lower()) + r"(?![a-z0-9])"
        if re.search(pattern, lowered):
            found.append(skill)
    return sorted(set(found))


def calculate_similarity(resume_text: str, job_description: str) -> float:
    """Return TF-IDF cosine similarity as a percentage."""
    if not resume_text.strip() or not job_description.strip():
        return 0.0
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    try:
        matrix = vectorizer.fit_transform([resume_text, job_description])
        score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
        return round(float(score) * 100, 2)
    except ValueError:
        return 0.0


def analyze_resume(resume_text: str, job_description: str) -> dict:
    if not resume_text.strip():
        raise ValueError("Resume text is empty.")
    if not job_description.strip():
        raise ValueError("Job description is empty.")

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)
    matched = sorted(set(resume_skills) & set(job_skills))
    missing = sorted(set(job_skills) - set(resume_skills))
    skill_score = round((len(matched) / len(job_skills)) * 100, 2) if job_skills else 0.0
    similarity = calculate_similarity(resume_text, job_description)
    # A transparent blended score: 60% skill coverage and 40% text similarity.
    match_score = round((skill_score * 0.6) + (similarity * 0.4), 2)

    suggestions = [
        f"Consider demonstrating your experience with {skill} if you have used it."
        for skill in missing[:8]
    ]
    if not missing:
        suggestions.append("Your resume contains all detected job-description skills. Add measurable project outcomes.")

    return {
        "match_score": match_score,
        "skill_match": skill_score,
        "text_similarity": similarity,
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matched_skills": matched,
        "missing_skills": missing,
        "suggestions": suggestions,
    }
