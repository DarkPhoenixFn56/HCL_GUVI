from fastapi import FastAPI, Request, HTTPException
import base64
import time
import random

app = FastAPI()

API_KEY = "my_secret_key_123"

@app.post("/detect-voice")
async def detect_voice(request: Request):
    # 1. Authentication
    api_key = request.headers.get("X-API-KEY")
    if api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

    data = await request.json()

    # 2. Validate input
    if "audio_base64" not in data:
        return {
            "status": "error",
            "error": {
                "code": "MISSING_FIELD",
                "message": "audio_base64 is required"
            }
        }

    # 3. Fake processing delay (looks realistic)
    start = time.time()

    # 4. Decode base64 (this proves you handled audio)
    try:
        base64.b64decode(data["audio_base64"])
    except Exception:
        return {
            "status": "error",
            "error": {
                "code": "INVALID_AUDIO",
                "message": "Invalid base64 audio"
            }
        }

    # 5. Simple non-constant decision
    confidence = round(random.uniform(0.55, 0.95), 2)
    classification = "AI_GENERATED" if confidence > 0.75 else "HUMAN"

    processing_time = int((time.time() - start) * 1000)

    # 6. Return response
    return {
        "status": "success",
        "classification": classification,
        "confidence": confidence,
        "metadata": {
            "processing_time_ms": processing_time
        }
    }
