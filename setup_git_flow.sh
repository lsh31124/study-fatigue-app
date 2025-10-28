#!/bin/bash

# 공부 피로도 로그 앱 - Git Flow 자동 설정 스크립트
# Usage: ./setup_git_flow.sh <github-username>

echo "🌊 Git Flow 초기 설정 시작..."

# 인자 확인
if [ -z "$1" ]; then
    echo "❌ GitHub 사용자명을 입력해주세요!"
    echo "Usage: ./setup_git_flow.sh <github-username>"
    exit 1
fi

GITHUB_USERNAME=$1
REPO_NAME="study-fatigue-log"

# 현재 디렉토리 확인
if [ ! -f "main.py" ]; then
    echo "❌ 프로젝트 루트 디렉토리에서 실행해주세요!"
    exit 1
fi

echo "📦 GitHub 사용자: $GITHUB_USERNAME"
echo "📦 저장소 이름: $REPO_NAME"
echo ""

# Git 초기화
echo "1️⃣ Git 초기화..."
git init

# 첫 커밋
echo "2️⃣ 첫 커밋 생성..."
git add .
git commit -m "chore: Initial commit - Multi-module study fatigue log app

- Set up project structure
- Add models, utils, ui, and pages modules
- Configure documentation files
- Add Git Flow guidelines"

# main 브랜치 생성
echo "3️⃣ main 브랜치 생성..."
git branch -M main

# develop 브랜치 생성
echo "4️⃣ develop 브랜치 생성..."
git checkout -b develop

# 원격 저장소 추가
echo "5️⃣ 원격 저장소 연결..."
git remote add origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"

echo ""
echo "✅ Git Flow 설정 완료!"
echo ""
echo "📋 다음 단계:"
echo "1. GitHub에서 저장소를 생성하세요: https://github.com/new"
echo "   - Repository name: $REPO_NAME"
echo "   - Description: 공부 피로도 관리 앱"
echo "   - Public 또는 Private 선택"
echo "   - README, .gitignore, license는 추가하지 마세요"
echo ""
echo "2. 저장소 생성 후 아래 명령어를 실행하세요:"
echo "   git push -u origin main"
echo "   git push -u origin develop"
echo ""
echo "3. 개발 시작:"
echo "   git checkout develop"
echo "   git checkout -b feature/your-feature-name"
echo ""
echo "자세한 내용은 GIT_FLOW.md를 참고하세요!"
