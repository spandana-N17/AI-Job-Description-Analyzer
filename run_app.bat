@echo off
title AI Job Description Analyzer Runner
echo ==========================================
echo    AI Job Description Analyzer Runner
echo ==========================================
echo.

set PYTHON_EXE=python
where python >nul 2>nul
if %errorlevel% neq 0 (
    set PYTHON_EXE=python3
    where python3 >nul 2>nul
    if %errorlevel% neq 0 (
        set PYTHON_EXE=py
        where py >nul 2>nul
    )
)

echo [1/2] Installing Lighter Dependencies...
:: Install torch first with CPU only to save path length
%PYTHON_EXE% -m pip install torch --index-url https://download.pytorch.org/whl/cpu --no-warn-script-location
%PYTHON_EXE% -m pip install streamlit pandas transformers sentence-transformers --no-warn-script-location

echo.
echo [2/2] Launching the application...
%PYTHON_EXE% -m streamlit run app/streamlit_app.py

pause
