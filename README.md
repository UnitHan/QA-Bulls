<div align="center">
  <img src="./icon.png" width="200">
</div>

<h1 align="center">QA Bulls</h1>

<div align="center">

**Android ADB Desktop App for QA Testing**

![Version](https://img.shields.io/badge/version-1.14.2-blue?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey?style=flat-square)

</div>

---

## 📱 소개

QA Bulls는 QA 테스트를 위한 Android ADB 데스크톱 애플리케이션입니다. 
Android 디바이스를 쉽게 제어하고 모니터링할 수 있는 GUI 기반 ADB 래퍼입니다.

## ✨ 주요 기능

- 🖥️ **화면 미러링** - 실시간으로 디바이스 화면 확인
- 📁 **파일 탐색기** - 디바이스 파일 시스템 관리
- 📦 **애플리케이션 관리자** - 앱 설치/제거/실행
- ⚙️ **프로세스 모니터** - 실행 중인 프로세스 확인
- 🔍 **레이아웃 인스펙터** - UI 레이아웃 구조 분석
- 📊 **성능 모니터링** - CPU, 메모리, FPS 실시간 확인
- 📝 **Logcat 뷰어** - 로그 확인 및 필터링
- 💻 **대화형 쉘** - ADB 명령어 직접 실행
- 🌏 **다국어 지원** - 한국어, 영어, 중국어 등 10개 언어 지원

## 🚀 설치

### 필수 요구사항
- **ADB**: Android SDK Platform Tools 설치 필요
- **운영체제**: Windows 10+, macOS 10.15+, Linux

### 다운로드
빌드된 실행 파일은 프로젝트 빌드 후 `release/` 폴더에서 확인할 수 있습니다.

## 🛠️ 개발 환경 설정

### 1. 저장소 클론
```bash
git clone <repository-url>
cd qabulls
```

### 2. 의존성 설치
```bash
npm install
```

### 3. ADB 및 Scrcpy 다운로드
```bash
npm run adb
npm run scrcpy
```

### 4. Android 서버 빌드
```bash
npm run server
```

### 5. 개발 모드 실행
```bash
npm run dev
```

다른 터미널에서 애플리케이션 실행:
```bash
npm run start
```

## 📦 빌드

### 전체 빌드
```bash
npm run build
npm run pack
```

### 플랫폼별 빌드
```bash
# Windows NSIS 설치 파일
npm run pack

# Windows APPX (Microsoft Store)
npm run pack:appx

# macOS DMG
npm run pack

# macOS App Store
npm run pack:mas
```

빌드된 파일은 `release/{version}/` 폴더에 생성됩니다.

## 🧪 개발 스크립트

```bash
npm run dev              # 개발 서버 시작
npm run build            # 프로덕션 빌드
npm run pack             # 배포용 패키지 생성
npm run format           # 코드 포맷팅
npm run lint             # ESLint 실행
npm run gen:icon         # 아이콘 생성
npm run gen:theme        # 테마 파일 생성
```

## 🏗️ 프로젝트 구조

```
qabulls/
├── src/
│   ├── main/          # Electron 메인 프로세스
│   ├── preload/       # Preload 스크립트
│   ├── renderer/      # React 렌더러 프로세스
│   ├── common/        # 공통 유틸리티 및 언어 파일
│   └── share/         # 공유 컴포넌트
├── server/            # Android 서버 (Gradle)
├── script/            # 빌드 스크립트
├── build/             # 빌드 리소스
└── resources/         # ADB 및 Scrcpy 바이너리
```

## 🌐 지원 언어

- 🇰🇷 한국어 (기본)
- 🇺🇸 English
- 🇨🇳 简体中文
- 🇹🇼 繁體中文
- 🇸🇦 العربية
- 🇫🇷 Français
- 🇷🇺 Русский
- 🇹🇷 Türkçe
- 🇪🇸 Español
- 🇵🇹 Português

## 🔧 기술 스택

- **Framework**: Electron 30.5.1
- **Frontend**: React 19.1.0, TypeScript 5.7.2
- **Build Tool**: Vite 6.0.7
- **State Management**: MobX 6.13.7
- **UI Components**: Luna (Custom)
- **ADB Client**: @devicefarmer/adbkit
- **Packaging**: electron-builder

## 📄 라이센스

MIT License

Copyright (c) 2026 UnitHan

---

<div align="center">
  Made with ❤️ for QA Testing
</div>
