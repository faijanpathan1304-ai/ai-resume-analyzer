
from io import BytesIO

from fastapi import FastAPI, File, Form, HTTPException, UploadFile, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pypdf import PdfReader

from app.analyzer import analyze_resume

app = FastAPI(
    title="AI Resume Analyzer & Job Matcher",
    description="Analyze resume skills and compare a resume with a job description.",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

templates = Jinja2Templates(directory="app/templates")


def extract_pdf_text(data: bytes) -> str:
    try:
        reader = PdfReader(BytesIO(data))
        return "\n".join(
            page.extract_text() or "" for page in reader.pages
        ).strip()
    except Exception as exc:
        raise ValueError(
            "Could not read this PDF. Please upload a valid, text-based PDF."
        ) from exc


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.post("/api/analyze")
async def analyze(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
):
    if not resume.filename or not resume.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF resume."
        )

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Please paste a job description."
        )

    data = await resume.read()

    if len(data) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF must be 5 MB or smaller."
        )

    try:
        resume_text = extract_pdf_text(data)

        if not resume_text:
            raise ValueError(
                "No selectable text found. Scanned PDFs need OCR and are not supported yet."
            )

        result = analyze_resume(resume_text, job_description)
        result["filename"] = resume.filename

        return result

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc)
        ) from exc


@app.get("/health")
async def health():
    return {"status": "ok"}
