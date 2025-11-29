@echo off
echo Starting the AI Chatbot Server...
echo.
cd /d "%~dp0"
call venv\Scripts\activate.bat
python -m uvicorn main:app --reload
pause

