@echo off
cd /d "C:\Users\Busra\Desktop\Projelerim\disleksi_proje"
set PYTHONDONTWRITEBYTECODE=1
for /f "usebackq delims=" %%I in (`powershell -NoProfile -Command "(Get-NetIPAddress -AddressFamily IPv4 | Where-Object { $_.IPAddress -notlike '169.254*' -and $_.IPAddress -ne '127.0.0.1' -and $_.InterfaceAlias -notlike '*Loopback*' } | Select-Object -First 1 -ExpandProperty IPAddress)"`) do set LOCAL_IP=%%I
echo.
echo Disleksi API sunum modu baslatiliyor...
echo.
echo Backend komutu:
echo python -m uvicorn scripts.end_to_end_demo:app --host 0.0.0.0 --port 8000
echo.
echo PC test:
echo http://127.0.0.1:8000/health
echo.
echo Telefon test:
echo http://%LOCAL_IP%:8000/health
echo.
echo Mobil uygulamada Ayarlar ^> Backend Ortami:
echo Local sec ve Local API adresini sununla ayni yap:
echo http://%LOCAL_IP%:8000
echo.
python -m uvicorn scripts.end_to_end_demo:app --host 0.0.0.0 --port 8000
pause
