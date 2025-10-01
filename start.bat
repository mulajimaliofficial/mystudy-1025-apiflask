@echo off
REM -------------------------------
REM Activate virtual environment
REM -------------------------------
IF EXIST venv (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
) ELSE (
    echo Virtual environment not found! Please create it first with "python -m venv venv"
    exit /b 1
)

REM -------------------------------
REM Set Flask environment variables
REM -------------------------------
echo Setting FLASK_APP...
set FLASK_APP=application:app
set FLASK_ENV=development
set APP_ENV=development

REM -------------------------------
REM Run Flask app with threading for better performance
REM -------------------------------
echo Starting Flask app...
flask run --host=0.0.0.0 --port=5000 --reload --with-threads

REM pause → Keeps the terminal open after exit so you can read errors.
pause
