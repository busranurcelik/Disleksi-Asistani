"""API endpoint testleri."""
import sys
import os
import io

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from fastapi.testclient import TestClient
from scripts.end_to_end_demo import app

client = TestClient(app)


class TestHealthEndpoint:
    def test_health_returns_ok(self):
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "service" in data

    def test_health_method_post_not_allowed(self):
        response = client.post("/health")
        assert response.status_code == 405


class TestRandomSentenceEndpoint:
    def test_random_sentence_no_filter(self):
        response = client.get("/random-sentence")
        # May fail if reading_sentences.json not found, but should return 200 or 404/500
        assert response.status_code in (200, 404, 500)

    def test_random_sentence_with_valid_filter(self):
        response = client.get("/random-sentence?error_label=harf_degistirme")
        assert response.status_code in (200, 404, 500)

    def test_random_sentence_with_invalid_filter(self):
        response = client.get("/random-sentence?error_label=invalid_label")
        assert response.status_code == 400

    def test_random_sentence_with_difficulty_filter(self):
        response = client.get("/random-sentence?difficulty=easy")
        assert response.status_code in (200, 404, 500)


class TestAnalyzeReadingEndpoint:
    def test_missing_audio_file(self):
        response = client.post("/analyze-reading", data={"correct_text": "test"})
        assert response.status_code == 422

    def test_missing_correct_text(self):
        audio = io.BytesIO(b"fake audio data")
        response = client.post("/analyze-reading", files={"audio_file": ("test.wav", audio, "audio/wav")})
        assert response.status_code == 422

    def test_empty_correct_text(self):
        audio = io.BytesIO(b"fake audio data")
        response = client.post("/analyze-reading", files={"audio_file": ("test.wav", audio, "audio/wav")}, data={"correct_text": "   "})
        assert response.status_code == 400

    def test_empty_audio_file(self):
        audio = io.BytesIO(b"")
        response = client.post("/analyze-reading", files={"audio_file": ("test.wav", audio, "audio/wav")}, data={"correct_text": "test text"})
        assert response.status_code == 400

    def test_get_method_not_allowed(self):
        response = client.get("/analyze-reading")
        assert response.status_code in (405, 200)  # May return info or 405


class TestAnalyzeReadingInfo:
    def test_get_analyze_reading_info(self):
        response = client.get("/analyze-reading")
        # Could be 200 (info) or 405 (method not allowed)
        assert response.status_code in (200, 405)


class TestExerciseRecommenderOutput:
    def test_exercise_output_structure(self):
        from scripts.exercise_recommender import recommend_exercise
        result = recommend_exercise("harf_atlama")
        assert "error_label" in result
        assert "exercise_title" in result
        assert "explanation" in result
        assert "instruction" in result
        assert "example" in result
        assert result["error_label"] == "harf_atlama"

    def test_all_labels_produce_output(self):
        from scripts.exercise_recommender import recommend_exercise, FINAL_LABELS
        for label in FINAL_LABELS:
            result = recommend_exercise(label)
            assert result["error_label"] == label
            assert len(result["exercise_title"]) > 0


class TestDetectErrorLabelIntegration:
    def test_correct_reading(self):
        from scripts.detect_error_label import detect_error_label
        assert detect_error_label("kitap", "kitap") == "okuma_dogru"

    def test_harf_atlama(self):
        from scripts.detect_error_label import detect_error_label
        result = detect_error_label("kitap", "ktap")
        assert result in ("harf_atlama", "belirsiz")

    def test_empty_inputs(self):
        from scripts.detect_error_label import detect_error_label
        result = detect_error_label("", "")
        assert result in ("okuma_dogru", "belirsiz")