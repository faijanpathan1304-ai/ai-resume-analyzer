from app.analyzer import analyze_resume, calculate_similarity, extract_skills


def test_extract_skills():
    skills = extract_skills("I build Python APIs with FastAPI and PostgreSQL.")
    assert "python" in skills
    assert "fastapi" in skills
    assert "postgresql" in skills


def test_similarity_identical_text():
    text = "Python developer building REST API applications"
    assert calculate_similarity(text, text) == 100.0


def test_analyze_resume_reports_missing_skills():
    result = analyze_resume(
        "Python developer with SQL and Git experience.",
        "We need Python, SQL, Docker and AWS."
    )
    assert "python" in result["matched_skills"]
    assert "sql" in result["matched_skills"]
    assert "docker" in result["missing_skills"]
    assert "aws" in result["missing_skills"]
    assert 0 <= result["match_score"] <= 100
