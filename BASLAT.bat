@echo off
chcp 65001 >nul
title CV Değerlendirme Sistemi

echo.
echo  ╔══════════════════════════════════════════════════╗
echo  ║       📄 CV Değerlendirme Sistemi                ║
echo  ║       Yapay Zeka Destekli İK Analizi             ║
echo  ╚══════════════════════════════════════════════════╝
echo.

:: ── Ollama kontrolü ──
echo  [1/2] Ollama kontrol ediliyor...
curl -s http://localhost:11434/api/tags >nul 2>&1
if %errorlevel% neq 0 (
    echo  ❌ Ollama çalışmıyor! Lütfen Ollama uygulamasını başlatın.
    echo  Ollama genellikle bilgisayar açıldığında otomatik başlar.
    echo  Başlamadıysa, Başlat menüsünden "Ollama" yazarak açın.
    pause
    exit /b
)
echo  ✅ Ollama çalışıyor.

:: ── Streamlit başlat ──
echo  [2/2] Uygulama başlatılıyor...
echo.
echo  ══════════════════════════════════════════════════
echo   Tarayıcınızda açılacak adres:
echo   👉  http://localhost:8501
echo  ══════════════════════════════════════════════════
echo.
echo  ⚠️  Bu pencereyi KAPATMAYIN! Uygulama çalışmaya devam etsin.
echo  Durdurmak için bu pencerede Ctrl+C tuşlarına basın.
echo.

python -m streamlit run "%~dp0app.py" --server.headless true
pause
