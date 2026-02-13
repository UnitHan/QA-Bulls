@echo off
chcp 65001 >nul
setlocal

REM 로컬 Gradle 사용자 홈 설정
set GRADLE_USER_HOME=%~dp0.gradle-local

echo ====================================
echo Gradle 빌드 문제 해결 스크립트
echo ====================================
echo.
echo Gradle 캐시 위치: %GRADLE_USER_HOME%
echo.

echo [1단계] 모든 Gradle Daemon 중지...
cd server
call gradlew.bat --stop 2>nul
cd ..
echo ✓ Gradle Daemon 중지 완료
echo.

echo [2단계] 모든 Java 프로세스 강제 종료...
taskkill /F /IM java.exe 2>nul
if %errorlevel% equ 0 (
    echo ✓ Java 프로세스 종료됨
    timeout /t 2 /nobreak >nul
    echo ✓ 대기 완료
) else (
    echo ℹ 실행 중인 Java 프로세스 없음
)
echo.

echo [3단계] 로컬 Gradle 캐시 삭제...
if exist "%GRADLE_USER_HOME%" (
    rmdir /S /Q "%GRADLE_USER_HOME%" 2>nul
    echo ✓ 로컬 캐시 삭제 완료
)
if exist "%USERPROFILE%\.gradle\caches\8.9" (
    rmdir /S /Q "%USERPROFILE%\.gradle\caches\8.9" 2>nul
    echo ✓ 시스템 캐시 삭제 완료
)
if exist "%USERPROFILE%\.gradle\daemon" (
    rmdir /S /Q "%USERPROFILE%\.gradle\daemon" 2>nul
)
echo.

echo [4단계] 빌드 시도 중...
echo.
call npm run server
if %errorlevel% equ 0 (
    echo.
    echo ====================================
    echo ✓ 빌드 성공!
    echo ====================================
) else (
    echo.
    echo ====================================
    echo ✗ 빌드 실패 - Windows Defender 설정 필요
    echo ====================================
    echo.
    echo Windows Defender가 Gradle 파일을 차단하고 있습니다.
    echo.
    echo 해결 방법:
    echo 1. PowerShell을 **관리자 권한**으로 실행
    echo 2. 다음 명령 실행:
    echo    cd C:\qabulls
    echo    .\fix-defender.ps1
    echo.
    echo 또는 수동으로:
    echo - Windows 보안 ^> 바이러스 및 위협 방지
    echo - 설정 관리 ^> 제외 ^> 제외 추가
    echo - 폴더 선택 ^> 다음 경로 추가:
    echo   %USERPROFILE%\.gradle
    echo   %~dp0.gradle-local
    echo ====================================
)

endlocal
echo.
pause
