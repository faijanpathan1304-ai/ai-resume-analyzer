# CVGenius — AI Resume Analyzer & Job Matcher

A Python project that compares a PDF resume with a job description and produces an explainable match report. Built with FastAPI, scikit-learn, PyPDF, HTML, CSS and JavaScript.

## Features

- Upload a text-based PDF resume (up to 5 MB).
- Extract common technical and professional skills from the resume and job description.
- Show matched skills and skills mentioned in the job description but not detected in the resume.
- Calculate TF-IDF cosine text similarity.
- Calculate a blended match score (60% skill coverage + 40% text similarity).
- Download a plain-text analysis report.
- Interactive responsive interface and automatically generated API documentation.
- Unit tests for the analysis engine.

## Project structure

```text
ai-resume-analyzer/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── analyzer.py
│   ├── templates/
│   │   └── index.html
│   └── static/
│       ├── app.js
│       └── style.css
├── tests/
│   └── test_analyzer.py
├── requirements.txt
└── README.md
```

## Run locally (Windows PowerShell)

1. Install Python 3.10 or newer.
2. Clone the repository and open its folder:

   ```powershell
   git clone https://github.com/faijanpathan1304-ai/ai-resume-analyzer.git
   cd ai-resume-analyzer
   ```

3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run commands using the environment's Python directly:
   `\.venv\Scripts\python.exe -m pip install -r requirements.txt`

4. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Start the server:

   ```powershell
   python -m uvicorn app.main:app --reload
   ```

6. Open http://127.0.0.1:8000 in your browser. API documentation is at http://127.0.0.1:8000/docs.

## Run tests

```powershell
python -m pytest -q
```

## API

### `POST /api/analyze`

Content type: `multipart/form-data`

| Field | Type | Description |
| --- | --- | --- |
| `resume` | PDF file | Text-based PDF resume, max 5 MB |
| `job_description` | string | Job description text |

The response includes `match_score`, `skill_match`, `text_similarity`, `resume_skills`, `job_skills`, `matched_skills`, `missing_skills`, and `suggestions`.

### `GET /health`

Returns `{"status":"ok"}` when the API is running.

## How the score works

- **Skill coverage:** detected job skills also detected in the resume divided by all detected job skills.
- **Text similarity:** TF-IDF vectorization and cosine similarity between the resume text and job description.
- **Overall score:** 60% skill coverage + 40% text similarity.

This is a transparent learning/demo metric, not a validated hiring score. It should not be used as the sole basis for employment decisions.

## Limitations and future improvements

- Current PDF extraction expects selectable text; scanned PDFs need OCR.
- Skill detection uses a curated keyword list and may miss synonyms or context.
- Future work: transformer-based semantic embeddings, OCR, configurable skill taxonomies, recruiter dashboards, user authentication, and PDF report export.

## Privacy

The demo processes uploaded PDF bytes in memory and does not intentionally save resumes. Deployments should add appropriate security, privacy, retention, and abuse protections before handling real candidate data.

## License

MIT
