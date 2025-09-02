@echo off
echo Starting Note App...

echo.
echo Setting up Backend...
cd backend
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate

echo Installing backend dependencies...
pip install -r requirements.txt

echo Starting FastAPI server...
start "Backend Server" cmd /k "uvicorn main:app --reload --port 8000"

cd ..

echo.
echo Setting up Frontend...
cd frontend

echo Installing frontend dependencies...
call npm install

echo Starting React development server...
start "Frontend Server" cmd /k "npm start"

echo.
echo Both servers are starting...
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo API Docs: http://localhost:8000/docs

pause
