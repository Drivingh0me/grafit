@echo off
call "%~dp0venv\Scripts\activate.bat"
python "%~dp0grafit.py" -E
pause
