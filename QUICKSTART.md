# 🚀 빠른 시작 가이드

## 1분 안에 시작하기!

### Windows 사용자

```bash
# 1. 프로젝트 폴더 열기
cd study_fatigue_app

# 2. 가상환경 생성 및 활성화
python -m venv venv
venv\Scripts\activate

# 3. 패키지 설치
pip install streamlit pandas plotly

# 4. 실행!
streamlit run main.py
```

### Mac/Linux 사용자

```bash
# 1. 프로젝트 폴더 열기
cd study_fatigue_app

# 2. 가상환경 생성 및 활성화
python3 -m venv venv
source venv/bin/activate

# 3. 패키지 설치
pip install streamlit pandas plotly

# 4. 실행!
streamlit run main.py
```

---

## ✅ 성공 확인

가상환경이 활성화되면 이렇게 보입니다:

```
(venv) C:\Users\YourName\study_fatigue_app>
```

브라우저가 자동으로 열리면서 앱이 실행됩니다!

주소: `http://localhost:8501`

---

## 🛑 다음에 다시 실행할 때

```bash
# 1. 프로젝트 폴더로 이동
cd study_fatigue_app

# 2. 가상환경 활성화만 하면 됩니다!
venv\Scripts\activate     # Windows
source venv/bin/activate  # Mac/Linux

# 3. 실행
streamlit run main.py
```

---

## ❌ 문제가 생기면?

### 패키지 설치 오류
→ **관리자 권한**으로 터미널 실행

### 가상환경 활성화 안됨 (PowerShell)
```bash
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\Activate.ps1
```

### Python이 안 깔려있어요
→ [Python 공식 사이트](https://www.python.org/downloads/)에서 다운로드

---

## 📚 자세한 내용은?

`README.md` 파일을 확인하세요!
