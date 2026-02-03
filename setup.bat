@echo off
REM College Information Portal Setup Script for Windows

echo ==========================================
echo College Information Portal Setup
echo ==========================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed. Please install Python 3.8 or higher.
    echo Download from: https://python.org
    pause
    exit /b 1
)

echo SUCCESS: Python found
python --version

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo SUCCESS: Virtual environment created successfully
) else (
    echo SUCCESS: Virtual environment already exists
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo SUCCESS: Dependencies installed successfully

REM Run migrations
echo Running database migrations...
python manage.py migrate
if errorlevel 1 (
    echo ERROR: Database migration failed
    pause
    exit /b 1
)
echo SUCCESS: Database migrations completed

REM Collect static files
echo Collecting static files...
python manage.py collectstatic --noinput
if errorlevel 1 (
    echo ERROR: Failed to collect static files
    pause
    exit /b 1
)
echo SUCCESS: Static files collected

echo.
echo ==========================================
echo SUCCESS: Setup completed successfully!
echo ==========================================
echo.
echo Next Steps:
echo 1. Create a superuser (admin account):
echo    venv\Scripts\activate.bat
echo    python manage.py createsuperuser
echo.
echo 2. Start the development server:
echo    venv\Scripts\activate.bat
echo    python manage.py runserver 8080
echo.
echo 3. Access the application:
echo    Main Website: http://127.0.0.1:8080/
echo    Admin Panel: http://127.0.0.1:8080/admin/
echo    Login Selection: http://127.0.0.1:8080/users/login-selection/
echo.
echo For more information, see README.md
echo ==========================================

pause
