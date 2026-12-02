@echo off
cd /d %~dp0
if not exist .venv (
  echo Creating virtual environment...
  python -m venv .venv
)
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 goto error
 echo Starting Telecom Knowledge Assistant...
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
 goto end
:error
echo Installation failed. Check Python installation and internet connection.
:end
pause
