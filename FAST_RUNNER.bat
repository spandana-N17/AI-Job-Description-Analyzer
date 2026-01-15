@echo off
title AI Job Description Analyzer - Auto Setup & Run
echo ============================================================
echo    POWERFUL AUTO-SETUP: AI Job Description Analyzer
echo ============================================================
echo.

:: 1. Detection
set PYTHON_EXE=python
where python >nul 2>nul
if %errorlevel% neq 0 (
    set PYTHON_EXE=python3
    where python3 >nul 2>nul
    if %errorlevel% neq 0 (
        set PYTHON_EXE=py
        where py >nul 2>nul
        if %errorlevel% neq 0 (
            echo [ERROR] Python not found! Please install Python from python.org
            pause
            exit /b 1
        )
    )
)

:: 2. Create Virtual Environment (Avoids deep AppData paths)
echo [1/4] Creating a clean Virtual Environment...
%PYTHON_EXE% -m venv venv
if %errorlevel% neq 0 (
    echo [ERROR] Failed to create virtual environment. 
    pause
    exit /b 1
)

:: 3. Install Dependencies in Venv
echo [2/4] Installing lighter AI libraries (CPU-Optimized)...
call venv\Scripts\activate.bat
python -m pip install --upgrade pip
:: Force CPU torch to avoid the deep CUDA path error
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu --no-warn-script-location
python -m pip install streamlit pandas transformers sentence-transformers --no-warn-script-location

:: 4. Final Launch
echo.
echo [3/4] Everything is ready! 
echo [4/4] Launching the AI Dashboard...
echo.
python -m streamlit run app/streamlit_app.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Something went wrong. 
    pause
)
