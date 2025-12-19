@echo off
echo ================================
echo Task Manager - Backend Setup
echo ================================
echo.

cd backend

echo Creating virtual environment...
python -m venv venv

echo.
echo Activating virtual environment...
call venv\Scripts\activate

echo.
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo ================================
echo Setup Complete!
echo ================================
echo.
echo To start the backend:
echo 1. cd backend
echo 2. venv\Scripts\activate
echo 3. python app.py
echo.
echo To run tests:
echo python -m pytest tests/ -v
echo.
pause
