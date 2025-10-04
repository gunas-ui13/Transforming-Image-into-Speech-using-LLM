@echo off
echo 🚀 Starting AI Image-to-Story Converter Web Application
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "env\Scripts\activate.bat" (
    echo ⚠️  Virtual environment not found
    echo Creating virtual environment...
    python -m venv env
    if errorlevel 1 (
        echo ❌ Failed to create virtual environment
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call env\Scripts\activate.bat

REM Install dependencies if requirements file exists
if exist "requirements_flask.txt" (
    echo 📦 Installing dependencies...
    pip install -r requirements_flask.txt
)

REM Check if .env file exists
if not exist ".env" (
    echo ⚠️  .env file not found
    echo Please create a .env file with your API tokens:
    echo HUGGINGFACE_API_TOKEN=your_token_here
    echo OPENAI_API_KEY=your_key_here (optional)
    echo.
    echo Press any key to continue anyway...
    pause >nul
)

REM Start the Flask application
echo 🎯 Starting Flask application...
echo 🌐 Open your browser and go to: http://localhost:5000
echo ⏹️  Press Ctrl+C to stop the application
echo ============================================================
echo.

python app_flask.py

REM Keep window open if there's an error
if errorlevel 1 (
    echo.
    echo ❌ Application stopped with an error
    pause
)

