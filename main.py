from fastapi import FastAPI, UploadFile, File, Form
from pydantic import BaseModel
from typing import Optional
from fastapi.middleware.cors import CORSMiddleware
import uuid
from datetime import datetime

# Initialize app
app = FastAPI(
    title="!pardafaash",
    description="Deepfake detection API (image, audio, video) + reporting",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------
# Request/Response Models
# ---------------------------
class AnalyzeResponse(BaseModel):
    content_id: str
    type: str
    deepfake: bool
    confidence: float
    message: str

class ReportRequest(BaseModel):
    content_id: str
    reason: Optional[str] = "Deepfake detected"

class ReportResponse(BaseModel):
    status: str
    message: str

# ---------------------------
# Dummy Detection (MVP stub)
# ---------------------------
def detect_from_file(file):
    return {"type": "video", "deepfake": True, "confidence": 0.92, "message": "Deepfake detected from file."}

def detect_from_url(url):
    return {"type": "image", "deepfake": False, "confidence": 0.15, "message": "No deepfake found from URL."}

# ---------------------------
# Endpoints
# ---------------------------
@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze_file(file: Optional[UploadFile] = File(None), url: Optional[str] = Form(None)):
    if not file and not url:
        return AnalyzeResponse(
            content_id=str(uuid.uuid4()),
            type="unknown",
            deepfake=False,
            confidence=0.0,
            message="No file or URL provided."
        )

    if file:
        result = detect_from_file(file)
    else:
        result = detect_from_url(url)

    content_id = str(uuid.uuid4())

    return AnalyzeResponse(
        content_id=content_id,
        type=result["type"],
        deepfake=result["deepfake"],
        confidence=result["confidence"],
        message=result["message"]
    )

@app.post("/report", response_model=ReportResponse)
async def report_deepfake(report: ReportRequest):
    # Dummy response for MVP
    return ReportResponse(status="success", message=f"Report submitted for {report.content_id}")

@app.get("/feed")
def get_feed():
    return [
        {
            "tweet": "🚨 ALERT: Deepfake detected in India! Alerting local cybersecurity hubs.",
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        },
        {
            "tweet": "⚠️ ALERT: Deepfake audio flagged in Europe. Authorities notified.",
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    ]

@app.get("/verify/{tweet_id}")
async def verify_tweet(tweet_id: str):
    # Dummy verification
    return {"tweet_id": tweet_id, "status": "verified", "source": "MVP stub"}

# ---------------------------
# Run locally
# ---------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
