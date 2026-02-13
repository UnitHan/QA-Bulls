# 관리자 권한 확인
$currentPrincipal = New-Object Security.Principal.WindowsPrincipal([Security.Principal.WindowsIdentity]::GetCurrent())
$isAdmin = $currentPrincipal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    Write-Host "=====================================" -ForegroundColor Red
    Write-Host "관리자 권한이 필요합니다!" -ForegroundColor Red
    Write-Host "=====================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "PowerShell을 **관리자 권한**으로 다시 실행하세요:" -ForegroundColor Yellow
    Write-Host "1. 시작 메뉴에서 'PowerShell' 검색" -ForegroundColor Cyan
    Write-Host "2. '관리자 권한으로 실행' 클릭" -ForegroundColor Cyan
    Write-Host "3. 다음 명령 실행:" -ForegroundColor Cyan
    Write-Host "   cd C:\qabulls" -ForegroundColor Green
    Write-Host "   .\fix-defender.ps1" -ForegroundColor Green
    Write-Host ""
    pause
    exit 1
}

Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "Windows Defender 제외 설정" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""

$gradlePath = "$env:USERPROFILE\.gradle"
$projectGradlePath = "$PSScriptRoot\.gradle-local"

Write-Host "[1/3] 사용자 .gradle 폴더 제외 추가 중..." -ForegroundColor Yellow
try {
    Add-MpPreference -ExclusionPath $gradlePath -ErrorAction Stop
    Write-Host "✓ 제외 추가 완료: $gradlePath" -ForegroundColor Green
} catch {
    Write-Host "✗ 실패: $_" -ForegroundColor Red
}
Write-Host ""

Write-Host "[2/3] 프로젝트 .gradle-local 폴더 제외 추가 중..." -ForegroundColor Yellow
try {
    if (-not (Test-Path $projectGradlePath)) {
        New-Item -ItemType Directory -Path $projectGradlePath -Force | Out-Null
    }
    Add-MpPreference -ExclusionPath $projectGradlePath -ErrorAction Stop
    Write-Host "✓ 제외 추가 완료: $projectGradlePath" -ForegroundColor Green
} catch {
    Write-Host "✗ 실패: $_" -ForegroundColor Red
}
Write-Host ""

Write-Host "[3/3] 현재 제외 목록 확인 중..." -ForegroundColor Yellow
$exclusions = (Get-MpPreference).ExclusionPath | Where-Object { $_ -match "gradle" }
if ($exclusions) {
    Write-Host "✓ Gradle 관련 제외 목록:" -ForegroundColor Green
    $exclusions | ForEach-Object { Write-Host "  - $_" -ForegroundColor Cyan }
} else {
    Write-Host "⚠ Gradle 관련 제외 항목이 없습니다" -ForegroundColor Yellow
}
Write-Host ""

Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "✓ 설정 완료!" -ForegroundColor Green
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "이제 빌드를 다시 시도하세요:" -ForegroundColor Yellow
Write-Host "  .\fix-gradle.bat" -ForegroundColor Green
Write-Host ""
pause
