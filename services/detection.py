import random
import mimetypes
from pathlib import Path
from fastapi import UploadFile

def detect_from_file(file: UploadFile):
    """
    Detect deepfake from an uploaded file.
    Currently: mock detection using file type + random confidence.
    """
    # Guess file type
    mime_type, _ = mimetypes.guess_type(file.filename)
    
    if mime_type:
        if "image" in mime_type:
            content_type = "image"
        elif "audio" in mime_type:
            content_type = "audio"
        elif "video" in mime_type:
            content_type = "video"
        else:
            content_type = "unknown"
    else:
        content_type = "unknown"

    # Mock result
    confidence = round(random.uniform(0.5, 1.0), 2)
    deepfake = confidence > 0.75

    return {
        "type": content_type,
        "deepfake": deepfake,
        "confidence": confidence,
        "message": f"{'Deepfake' if deepfake else 'Clean'} detected with {confidence*100:.1f}% confidence."
    }


def detect_from_url(url: str):
    """
    Detect deepfake from a given URL.
    Currently: mock detection with random confidence.
    """
    # Check file extension in URL
    ext = Path(url).suffix.lower()
    if ext in [".jpg", ".png", ".jpeg"]:
        content_type = "image"
    elif ext in [".mp3", ".wav"]:
        content_type = "audio"
    elif ext in [".mp4", ".avi", ".mov"]:
        content_type = "video"
    else:
        content_type = "unknown"

    confidence = round(random.uniform(0.5, 1.0), 2)
    deepfake = confidence > 0.75

    return {
        "type": content_type,
        "deepfake": deepfake,
        "confidence": confidence,
        "message": f"{'Deepfake' if deepfake else 'Clean'} detected with {confidence*100:.1f}% confidence."
    }
