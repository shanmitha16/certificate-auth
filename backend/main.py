from fastapi import FastAPI, UploadFile, Depends, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

class DummyAnalyzer:
    def analyze(self, file):
        return {"verdict": "Real", "confidence": 0.95}

app = FastAPI()
analyzer = DummyAnalyzer()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"],
)

@app.post("/api/upload")
async def upload_certificate(file: UploadFile):
    result = analyzer.analyze(file.filename)
    return {"filename": file.filename, "analysis": result}

class Review(BaseModel):
    manual_verdict: str
    reviewer_notes: Optional[str] = None

@app.post("/api/admin/certificates/{certificate_id}/review")
async def review_certificate(certificate_id: str, review: Review):
    return {"id": certificate_id, "review": review.dict()}

@app.get("/api/admin/certificates/pending")
async def pending_reviews():
    return [{"id": "1", "filename": "sample.pdf", "analysis_status": "Pending", "verdict": "Suspicious"}]

@app.get("/api/stats")
async def stats():
    return {"total_processed": 42, "verdict_distribution": {"Real": 30, "Fake": 10, "Suspicious": 2}}
