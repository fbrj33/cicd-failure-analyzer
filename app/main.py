from fastapi import FastAPI
from pydantic import BaseModel
from app.services.analyzer import analyze_log

app = FastAPI(
    title="CI/CD Failure Analyzer",
    description="Analyze CI/CD pipeline logs and detect failure causes",
    version="1.0.0"
)


class LogRequest(BaseModel):
    log: str


@app.get("/")
def root():
    return {
        "message": "CI/CD Failure Analyzer is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/analyze")
def analyze(request: LogRequest):
    result = analyze_log(request.log)
    return result