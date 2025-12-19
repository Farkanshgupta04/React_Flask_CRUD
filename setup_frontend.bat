@echo off
echo ================================
echo Task Manager - Frontend Setup
echo ================================
echo.

cd frontend

echo Installing dependencies...
call npm install

echo.
echo ================================
echo Setup Complete!
echo ================================
echo.
echo To start the frontend:
echo 1. cd frontend
echo 2. npm start
echo.
echo The app will open at http://localhost:3000
echo.
pause
