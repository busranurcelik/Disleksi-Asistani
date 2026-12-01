# Disleksi Asistanı (Dyslexia Reading Assistant)

**English:** A mobile reading assistant for individuals with dyslexia. The app records the user reading a sentence aloud, transcribes it using Whisper (Turkish), compares it with the target text, detects reading error types, and recommends personalized exercises.

**Türkçe özet:** Disleksi (okuma güçlüğü) olan bireyler için sesli okuma analizi ve kişiselleştirilmiş egzersiz önerisi sunan mobil asistan. Kullanıcı bir cümleyi sesli okur; sistem sesi metne çevirir, hedef metinle karşılaştırır, hata türünü belirler ve uygun egzersiz önerir.

## Features

- **Speech-to-Text:** OpenAI Whisper Medium (Turkish) with noise reduction.
- **Error Detection:** Rule-based (Levenshtein distance, SequenceMatcher, soft/hard consonant pairs).
- **7 Error Labels:** harf_atlama, harf_ekleme, harf_degistirme, harf_yer_degistirme, kelime_degistirme, belirsiz, okuma_dogru.
- **Exercise Recommendation:** Personalized exercises based on detected error type.
- **Reading Sessions:** 10-sentence sessions with overall analysis summary.
- **Metrics:** WER, CER, exact match rate per user.
- **Mobile App:** Flutter (Android) with auth, reading, exercises, history, profile, settings.
- **Backend:** FastAPI with deployment configs (Render, Railway, HuggingFace).
- **TTS:** Text-to-speech for sentence reading.

## Technologies

- **Backend:** Python 3.11, FastAPI, Uvicorn, OpenAI Whisper, NumPy, imageio-ffmpeg
- **Frontend:** Flutter (Dart), HTTP, record, audioplayers, flutter_tts, shared_preferences
- **Deployment:** Render (render.yaml), Railway, HuggingFace Spaces (Docker)

## Architecture

```
Mobile App (Flutter) → FastAPI Backend → Whisper STT → Error Detection → Exercise Recommendation
```

- Mobile app records audio and sends it to the backend.
- Backend transcribes audio (Whisper Medium, Turkish), compares with target text, detects error type, recommends exercise.
- Reading sentences are loaded from local assets (no backend dependency for sentences).

## Setup

### Backend

```powershell
cd disleksi_proje
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
py -m uvicorn scripts.end_to_end_demo:app --host 0.0.0.0 --port 8000
```

Health check: `http://localhost:8000/health`

### Mobile App

```powershell
cd disleksi_proje\mobile_app
flutter pub get
flutter run
```

Set the backend URL in app settings (default: `http://10.60.109.168:8000`).

## AI / NLP Approach

- **Whisper:** Real machine learning model for speech-to-text (Turkish).
- **Error Detection:** Rule-based (NOT machine learning). Uses Levenshtein distance, SequenceMatcher, and soft/hard consonant pair detection.
- **Exercise Recommendation:** Rule-based (fixed exercises per error label).

Note: The error detection is rule-based, not a trained ML model. Whisper is the only ML component.

## Tests

45 Python unit tests covering error detection, exercise recommendation, and API endpoints. Run with:

```powershell
python -m pytest tests/ -v
```

## Security & Privacy Limitations

- **CORS:** Currently allows all origins (`*`). For production, set `CORS_ORIGINS` env var to restrict.
- **Cleartext traffic:** Disabled for release builds via `network_security_config.xml`. Debug builds allow cleartext for local development.
- **Hardcoded IP:** Default API URL is `http://10.60.109.168:8000`. Override via app settings or `--dart-define=API_BASE_URL=...`.
- **Plaintext passwords:** Stored in SharedPreferences (local only, no backend auth). This is a **demo/portfolio limitation** — the app does not provide secure authentication for real user accounts. Passwords are stored in plaintext in local device storage. For production use, a secure authentication system (backend auth + hashed passwords + secure token storage) must be implemented.
- **Service account JSON:** Google Cloud service account file must NOT be committed. Excluded via .gitignore.
- **Personal data:** Audio recordings and user labels contain personal data. Excluded via .gitignore.
- **No database:** User data stored locally (SharedPreferences).

## Limitations

- Rule-based error detection (no ML model for error classification).
- No backend authentication or user management.
- No database (local storage only).
- Debug APK only (no release build).
- Whisper Medium requires significant RAM (~1.5 GB model).
- Audio recordings contain personal data (excluded from version control).

## Medical Disclaimer

This application is an academic prototype for educational purposes. It is NOT a medical diagnostic tool. Reading analysis results should not be used for clinical diagnosis or treatment decisions. Consult a healthcare professional for dyslexia assessment.

## License

MIT.