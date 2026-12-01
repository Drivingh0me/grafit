@echo off
cd /d "%~dp0"

if not exist "venv\Scripts\python.exe" (
    echo Setting up virtual environment and installing requirements...
    python -m venv venv
    "venv\Scripts\python.exe" -m pip install --upgrade pip
    "venv\Scripts\python.exe" -m pip install -r requirements.txt
    echo Setup complete!
    echo.
)

"venv\Scripts\python.exe" "grafit.py" -E
pause
