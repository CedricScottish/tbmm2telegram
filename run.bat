@echo off

REM İlk script'i yeni bir komut penceresinde çalıştır
start cmd /k python segment.py

REM 10 saniye bekle
timeout /t 10 /nobreak >nul

REM İkinci script'i yeni bir komut penceresinde çalıştır
start cmd /k python transcribe.py
