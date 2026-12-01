# Disleksi Okuma Analizi Mobil Uygulamasi

Bu Flutter uygulamasi mevcut backend ile calisir.

Backend:

```powershell
python -m uvicorn scripts.end_to_end_demo:app --host 0.0.0.0 --port 8000
```

Uygulama cümleleri backend'deki `GET /random-sentence` endpoint'inden alir.
Bu endpoint `data/reading_sentences.json` dosyasini kullanir. Yani mobil
uygulamadaki cümle havuzu, bu projedeki 50 cümlelik havuzdur.

## VS Code ile Calistirma

`mobile_app` klasorunu VS Code ile ac.

Android emulator kullaniyorsan varsayilan adres:

```text
http://10.0.2.2:8000
```

Fiziksel telefon kullaniyorsan telefon ve bilgisayar ayni Wi-Fi aginda olmali.
`mobile_app/.vscode/launch.json` icindeki `Flutter Physical Device`
profilinde `192.168.1.100` yerine bilgisayarinin yerel IP adresini yaz.

Komutla calistirmak istersen:

```powershell
flutter pub get
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:8000
```

Fiziksel cihaz icin:

```powershell
flutter run --dart-define=API_BASE_URL=http://BILGISAYAR_IP_ADRESI:8000
```

## Akis

1. Uygulama backend'den rastgele cümle alir.
2. Kullanici cümleyi okur.
3. Kayit durunca ses dosyasi lokal session icinde saklanir.
4. 10 kayit tamamlaninca `Analizi Baslat` butonu gorunur.
5. Uygulama 10 sesi sirayla `POST /analyze-reading` endpoint'ine gonderir.
6. Genel analiz sayfasinda hata dagilimi, en cok zorlanilan alt tur ve
   egzersiz onerileri gosterilir.
