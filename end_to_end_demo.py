"""Render entrypoint for the reading analysis API.

Run on Render:
    uvicorn end_to_end_demo:app --host 0.0.0.0 --port $PORT
"""

import tempfile
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile

from scripts.detect_error_label import detect_error_label
from scripts.end_to_end_demo import transcribe_optimized
from scripts.exercise_recommender import recommend_exercise


app = FastAPI(title="Reading Analysis API", version="1.0.0")


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "reading-analysis-api"}


@app.post("/analyze-reading")
async def analyze_reading(
    audio_file: UploadFile = File(...),
    correct_text: str = Form(...),
):
    if not correct_text.strip():
        raise HTTPException(status_code=400, detail="correct_text bos olamaz.")

    suffix = Path(audio_file.filename or "").suffix or ".wav"

    try:
        audio_bytes = await audio_file.read()
        if not audio_bytes:
            raise HTTPException(status_code=400, detail="audio_file bos olamaz.")

        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_audio:
            temp_audio.write(audio_bytes)
            temp_audio_path = Path(temp_audio.name)

        try:
            stt_text = transcribe_optimized(temp_audio_path)
        finally:
            temp_audio_path.unlink(missing_ok=True)

        predicted_error_label = detect_error_label(correct_text, stt_text)
        exercise_recommendation = recommend_exercise(predicted_error_label)

        return {
            "stt_text": stt_text,
            "predicted_error_label": predicted_error_label,
            "exercise_recommendation": exercise_recommendation,
        }
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Okuma analizi sirasinda hata olustu: {exc}",
        ) from exc


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "end_to_end_demo:app",
        host="0.0.0.0",
        port=8000,
        reload=False,
    )
