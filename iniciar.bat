@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Mi Proposito
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8

if exist "%USERPROFILE%\anaconda3\Scripts\streamlit.exe" (
    "%USERPROFILE%\anaconda3\Scripts\streamlit.exe" run app.py
) else (
    streamlit run app.py
)

echo.
echo La app termino. Pulsa una tecla para salir.
pause >nul
