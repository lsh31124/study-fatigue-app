# 🚀 Git Flow 빠른 참조 가이드

## 📦 초기 설정 (한 번만)

### Windows
```bash
# 프로젝트 폴더에서 실행
setup_git_flow.bat YOUR_GITHUB_USERNAME

# 또는 수동 설정
git init
git add .
git commit -m "chore: Initial commit"
git branch -M main
git checkout -b develop
git remote add origin https://github.com/YOUR_USERNAME/study-fatigue-log.git
```

### Mac/Linux
```bash
# 실행 권한 부여
chmod +x setup_git_flow.sh

# 스크립트 실행
./setup_git_flow.sh YOUR_GITHUB_USERNAME

# 또는 수동 설정 (위와 동일)
```

### GitHub 저장소 생성 후
```bash
git push -u origin main
git push -u origin develop
```

---

## 🔄 일상적인 작업 흐름

### ✨ 새 기능 개발

```bash
# 1. develop 최신 버전 받기
git checkout develop
git pull origin develop

# 2. feature 브랜치 생성
git checkout -b feature/subject-filter

# 3. 코딩 작업
# ... 파일 수정 ...

# 4. 커밋
git add .
git commit -m "feat(history): Add subject filter"

# 5. develop에 머지
git checkout develop
git merge --no-ff feature/subject-filter

# 6. 푸시
git push origin develop

# 7. feature 브랜치 삭제
git branch -d feature/subject-filter
```

### 🐛 버그 수정

```bash
# 1. develop에서 bugfix 브랜치 생성
git checkout develop
git checkout -b bugfix/calculation-error

# 2. 버그 수정 후 커밋
git add .
git commit -m "fix(stats): Fix average calculation"

# 3. develop에 머지
git checkout develop
git merge --no-ff bugfix/calculation-error
git push origin develop

# 4. 브랜치 삭제
git branch -d bugfix/calculation-error
```

### 🚨 긴급 버그 수정 (Hotfix)

```bash
# 1. main에서 hotfix 브랜치 생성
git checkout main
git pull origin main
git checkout -b hotfix/v1.0.1

# 2. 긴급 수정
git add .
git commit -m "hotfix: Fix critical data loss bug"

# 3. main과 develop 둘 다 머지
git checkout main
git merge --no-ff hotfix/v1.0.1
git tag -a v1.0.1 -m "Hotfix v1.0.1"
git push origin main --tags

git checkout develop
git merge --no-ff hotfix/v1.0.1
git push origin develop

# 4. 브랜치 삭제
git branch -d hotfix/v1.0.1
```

### 🎯 릴리즈

```bash
# 1. develop에서 release 브랜치 생성
git checkout develop
git checkout -b release/v1.1.0

# 2. 버전 정보 업데이트
# version.py 수정
# CHANGELOG.md 업데이트
git add .
git commit -m "chore: Prepare release v1.1.0"

# 3. main과 develop 머지
git checkout main
git merge --no-ff release/v1.1.0
git tag -a v1.1.0 -m "Release v1.1.0"
git push origin main --tags

git checkout develop
git merge --no-ff release/v1.1.0
git push origin develop

# 4. 브랜치 삭제
git branch -d release/v1.1.0
```

---

## 📝 커밋 메시지 예시

### 기본 형식
```
<type>(<scope>): <subject>
```

### 자주 사용하는 타입

| Type | 설명 | 예시 |
|------|------|------|
| `feat` | 새 기능 | `feat(analytics): Add weekly chart` |
| `fix` | 버그 수정 | `fix(data): Fix duplicate entries` |
| `docs` | 문서 수정 | `docs: Update installation guide` |
| `style` | 코드 포맷팅 | `style: Fix indentation` |
| `refactor` | 리팩토링 | `refactor(utils): Simplify statistics code` |
| `test` | 테스트 추가 | `test: Add unit tests for DataManager` |
| `chore` | 기타 작업 | `chore: Update dependencies` |

### 상세 커밋 예시
```bash
feat(export): Add PDF export functionality

- Implement PDF generation using reportlab
- Add export button to history page
- Include charts and statistics in PDF

Closes #123
```

---

## 🏷️ 태그 관리

### 태그 생성
```bash
# Annotated tag (권장)
git tag -a v1.0.0 -m "Release version 1.0.0"

# 특정 커밋에 태그
git tag -a v1.0.0 <commit-hash> -m "Release version 1.0.0"
```

### 태그 푸시
```bash
# 단일 태그
git push origin v1.0.0

# 모든 태그
git push origin --tags
```

### 태그 삭제
```bash
# 로컬 삭제
git tag -d v1.0.0

# 원격 삭제
git push origin --delete v1.0.0
```

---

## 🔍 유용한 명령어

### 브랜치 확인
```bash
# 로컬 브랜치
git branch

# 원격 브랜치 포함
git branch -a

# 브랜치 그래프
git log --oneline --graph --all
```

### 변경사항 확인
```bash
# 상태 확인
git status

# 변경 내용 확인
git diff

# 커밋 히스토리
git log --oneline
```

### 되돌리기
```bash
# 마지막 커밋 취소 (변경사항 유지)
git reset --soft HEAD~1

# 마지막 커밋 취소 (변경사항 삭제)
git reset --hard HEAD~1

# 특정 파일만 되돌리기
git checkout -- <file>
```

### 임시 저장 (Stash)
```bash
# 현재 작업 임시 저장
git stash

# 목록 확인
git stash list

# 복원
git stash pop

# 삭제
git stash drop
```

---

## 🎨 브랜치 전략 다이어그램

```
main     ───●────────────●──────────●─────►
            │            │          │
         v1.0.0       v1.1.0     v2.0.0
            │            │          │
develop  ───●────●───●───●────●─────●─────►
                 │   │        │
feature/*        ●───┘        │
                              │
bugfix/*                      ●──┘

hotfix/*     ●───┘ (main에서 분기)
```

---

## 🚫 피해야 할 것들

### ❌ 하지 말아야 할 것
- main 브랜치에 직접 커밋
- develop 브랜치를 리베이스
- 푸시한 커밋을 force push로 수정
- 너무 큰 커밋 (여러 기능을 한 번에)
- 불명확한 커밋 메시지

### ✅ 해야 할 것
- 작은 단위로 자주 커밋
- 명확하고 설명적인 커밋 메시지
- develop을 항상 최신 상태로 유지
- 기능 완료 후 빠르게 머지
- 충돌 발생 시 즉시 해결

---

## 💡 팁과 트릭

### 1. 커밋 메시지 템플릿 설정
```bash
# .gitmessage 파일 생성
cat > ~/.gitmessage << 'EOF'
# <type>(<scope>): <subject>
#
# <body>
#
# <footer>
#
# Type: feat, fix, docs, style, refactor, test, chore
EOF

# Git에 템플릿 등록
git config --global commit.template ~/.gitmessage
```

### 2. 별칭(Alias) 설정
```bash
# 자주 쓰는 명령어 단축
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.st status
git config --global alias.lg "log --oneline --graph --all"
```

### 3. Git Flow 도구 사용
```bash
# 설치 (Mac)
brew install git-flow-avh

# 초기화
git flow init

# Feature 시작/완료
git flow feature start my-feature
git flow feature finish my-feature

# Release 시작/완료
git flow release start 1.1.0
git flow release finish 1.1.0
```

---

## 📚 더 알아보기

- **상세 가이드**: `GIT_FLOW.md`
- **기여 가이드**: `CONTRIBUTING.md`
- **변경 이력**: `CHANGELOG.md`
- **README**: `README.md`

---

## 🆘 도움이 필요하면?

1. `GIT_FLOW.md` 문서 확인
2. GitHub Issues에 질문 등록
3. Git 공식 문서: https://git-scm.com/doc
4. Git Flow 원문: https://nvie.com/posts/a-successful-git-branching-model/
