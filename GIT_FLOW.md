# 🌊 Git Flow 배포 가이드

이 프로젝트는 **Git Flow** 브랜치 전략을 사용합니다.

## 📋 브랜치 구조

```
main (production)           ← 배포용 안정 버전
  ↑
develop (development)       ← 개발 통합 브랜치
  ↑
feature/* (features)        ← 새 기능 개발
  ↑
hotfix/* (urgent fixes)     ← 긴급 버그 수정
  ↑
release/* (releases)        ← 릴리즈 준비
```

## 🚀 초기 설정

### 1. Git 저장소 초기화

```bash
cd study_fatigue_app

# Git 초기화
git init

# 첫 커밋
git add .
git commit -m "chore: Initial commit"

# develop 브랜치 생성
git checkout -b develop
```

### 2. GitHub 원격 저장소 연결

```bash
# GitHub에서 저장소 생성 후

# 원격 저장소 추가
git remote add origin https://github.com/YOUR_USERNAME/study-fatigue-log.git

# main 브랜치 푸시
git checkout -b main
git push -u origin main

# develop 브랜치 푸시
git checkout develop
git push -u origin develop
```

## 🔄 Git Flow 워크플로우

### ✨ 새 기능 개발

```bash
# develop 브랜치에서 시작
git checkout develop
git pull origin develop

# feature 브랜치 생성
git checkout -b feature/subject-filter

# 작업 후 커밋
git add .
git commit -m "feat: Add subject filter to history page"

# develop에 머지
git checkout develop
git merge --no-ff feature/subject-filter
git push origin develop

# feature 브랜치 삭제
git branch -d feature/subject-filter
```

### 🐛 버그 수정 (develop에서)

```bash
# develop 브랜치에서 시작
git checkout develop

# bugfix 브랜치 생성
git checkout -b bugfix/fatigue-calculation

# 작업 후 커밋
git add .
git commit -m "fix: Fix fatigue average calculation"

# develop에 머지
git checkout develop
git merge --no-ff bugfix/fatigue-calculation
git push origin develop

# bugfix 브랜치 삭제
git branch -d bugfix/fatigue-calculation
```

### 🚨 긴급 버그 수정 (main에서)

```bash
# main 브랜치에서 시작
git checkout main
git pull origin main

# hotfix 브랜치 생성
git checkout -b hotfix/v1.0.1

# 작업 후 커밋
git add .
git commit -m "hotfix: Fix critical data loss bug"

# main에 머지
git checkout main
git merge --no-ff hotfix/v1.0.1
git tag -a v1.0.1 -m "Version 1.0.1 - Critical bug fix"
git push origin main --tags

# develop에도 머지
git checkout develop
git merge --no-ff hotfix/v1.0.1
git push origin develop

# hotfix 브랜치 삭제
git branch -d hotfix/v1.0.1
```

### 🎯 릴리즈 준비

```bash
# develop 브랜치에서 시작
git checkout develop
git pull origin develop

# release 브랜치 생성
git checkout -b release/v1.1.0

# 버전 업데이트 및 마지막 수정
# (CHANGELOG.md 업데이트, 버전 번호 변경 등)
git add .
git commit -m "chore: Prepare release v1.1.0"

# main에 머지
git checkout main
git merge --no-ff release/v1.1.0
git tag -a v1.1.0 -m "Version 1.1.0"
git push origin main --tags

# develop에도 머지
git checkout develop
git merge --no-ff release/v1.1.0
git push origin develop

# release 브랜치 삭제
git branch -d release/v1.1.0
```

## 📝 커밋 메시지 규칙

### Conventional Commits 사용

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Type 종류

- `feat`: 새로운 기능 추가
- `fix`: 버그 수정
- `docs`: 문서 수정
- `style`: 코드 포맷팅, 세미콜론 누락 등
- `refactor`: 코드 리팩토링
- `test`: 테스트 코드 추가
- `chore`: 빌드 업무, 패키지 매니저 설정 등

### 예시

```bash
feat(analytics): Add weekly statistics chart

- Add plotly chart for weekly trends
- Implement data aggregation by week
- Add filter options for date range

Closes #123
```

```bash
fix(data): Fix duplicate entry bug

Fixed an issue where duplicate entries were created
when adding records quickly.

Fixes #456
```

## 🏷️ 버전 관리 (Semantic Versioning)

```
v<major>.<minor>.<patch>

예: v1.2.3
```

- **major**: 호환되지 않는 API 변경
- **minor**: 하위 호환되는 기능 추가
- **patch**: 하위 호환되는 버그 수정

### 태그 생성

```bash
# 태그 생성
git tag -a v1.0.0 -m "Initial release"

# 태그 푸시
git push origin v1.0.0

# 모든 태그 푸시
git push origin --tags
```

## 👥 협업 규칙

### Pull Request 프로세스

1. feature 브랜치에서 작업 완료
2. GitHub에서 `develop`으로 Pull Request 생성
3. 코드 리뷰 진행
4. 승인 후 머지
5. feature 브랜치 삭제

### 브랜치 명명 규칙

```
feature/기능명      예: feature/chart-export
bugfix/버그명       예: bugfix/date-format
hotfix/버그명       예: hotfix/data-corruption
release/버전        예: release/v1.2.0
```

## 🔧 Git Flow 도구 사용 (선택사항)

### 설치

```bash
# Windows (Git Bash)
git clone --recursive https://github.com/petervanderdoes/gitflow-avh.git
cd gitflow-avh
make install

# Mac
brew install git-flow-avh

# Linux
apt-get install git-flow
```

### 초기화

```bash
git flow init

# 기본 브랜치 이름 설정
# Production branch: main
# Development branch: develop
# Feature prefix: feature/
# Release prefix: release/
# Hotfix prefix: hotfix/
# Version tag prefix: v
```

### 사용 예시

```bash
# Feature 시작
git flow feature start subject-filter

# Feature 완료
git flow feature finish subject-filter

# Release 시작
git flow release start 1.1.0

# Release 완료
git flow release finish 1.1.0

# Hotfix 시작
git flow hotfix start critical-bug

# Hotfix 완료
git flow hotfix finish critical-bug
```

## 📊 브랜치 전략 다이어그램

```
main     ─────●─────────────●─────────●─────>
              │             │         │
              │        v1.0.0    v1.1.0
              │             │         │
develop  ─────●─────●───●───●─────●───●─────>
                    │   │         │
                    │   │         │
feature/*           ●───┘         │
                                  │
bugfix/*                          ●───┘
```

## 🎯 빠른 참조

### 일반 개발 흐름

```bash
# 1. 최신 develop 받기
git checkout develop
git pull origin develop

# 2. feature 브랜치 생성 및 작업
git checkout -b feature/new-feature
# ... 작업 ...
git add .
git commit -m "feat: Add new feature"

# 3. develop에 머지
git checkout develop
git merge --no-ff feature/new-feature
git push origin develop

# 4. 정리
git branch -d feature/new-feature
```

### 릴리즈 흐름

```bash
# 1. release 브랜치 생성
git checkout -b release/v1.0.0 develop

# 2. 버전 업데이트
git commit -m "chore: Bump version to 1.0.0"

# 3. main 및 develop에 머지
git checkout main
git merge --no-ff release/v1.0.0
git tag -a v1.0.0 -m "Release v1.0.0"

git checkout develop
git merge --no-ff release/v1.0.0

# 4. 푸시
git push origin main develop --tags
```

## 📚 추가 자료

- [Git Flow 원본 글](https://nvie.com/posts/a-successful-git-branching-model/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Semantic Versioning](https://semver.org/)

## 💡 팁

1. **작은 단위로 자주 커밋**하세요
2. **명확한 커밋 메시지**를 작성하세요
3. **develop 브랜치를 항상 최신 상태**로 유지하세요
4. **main 브랜치는 항상 배포 가능한 상태**를 유지하세요
5. **충돌은 최대한 빨리 해결**하세요
