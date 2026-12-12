:: Copyright (c) 2026 Phil Hunt
@echo off

for %%I in ("%~dp0.") do set "DirName=%%~nxI"

if "%1"=="install" (

    powershell -File "%~dp0\run\Console\install.ps1"

    powershell -File "%~dp0\schtasks\install.ps1"

    exit /b 0
)

if not exist "%~dp0\.venv\Scripts\activate.bat" (

    python -m venv "%~dp0\.venv"

)

call "%~dp0\.venv\Scripts\activate.bat"

pip install -r "%~dp0\requirements.txt"

pushd "%~dp0\.."
python -m "%DirName%.%1"
popd

call "%~dp0\.venv\Scripts\deactivate.bat"

