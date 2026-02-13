@echo off
echo Starting QA Bulls development environment...
echo.

echo [1/2] Starting Vite dev server in background (hidden)...
cscript //nologo start-dev-hidden.vbs

echo [2/2] Waiting for build to complete (20 seconds)...
timeout /t 20 /nobreak

echo.
echo Starting Electron app...
npm start

pause
