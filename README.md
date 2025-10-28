# 📚 공부 피로도 로그 앱 (Multi-Module)

파이썬 Streamlit으로 만든 멀티 모듈 구조의 공부 피로도 관리 앱입니다.

## 📁 프로젝트 구조

```
study_fatigue_app/
├── main.py                 # 메인 실행 파일
├── requirements.txt        # 의존성 패키지
├── README.md              # 프로젝트 설명
│
├── models/                # 데이터 모델
│   ├── __init__.py
│   └── study_log.py       # StudyLog 클래스
│
├── utils/                 # 유틸리티 모듈
│   ├── __init__.py
│   ├── data_manager.py    # 데이터 관리
│   ├── statistics.py      # 통계 계산
│   ├── file_exporter.py   # 파일 내보내기
│   └── session.py         # 세션 상태 관리
│
├── ui/                    # UI 컴포넌트
│   ├── __init__.py
│   ├── header.py          # 헤더
│   └── sidebar.py         # 사이드바
│
└── pages/                 # 페이지 모듈
    ├── __init__.py
    ├── dashboard.py       # 대시보드
    ├── add_record.py      # 새 기록 추가
    ├── history.py         # 기록 히스토리
    └── analytics.py       # 통계 분석
```

## 🚀 실행 방법

### 방법 1: 가상환경 사용 (권장) ⭐

가상환경을 사용하면 프로젝트별로 독립된 패키지 환경을 구성할 수 있어 패키지 충돌을 방지할 수 있습니다.

#### Windows

```bash
# 1. 프로젝트 폴더로 이동
cd study_fatigue_app

# 2. 가상환경 생성
python -m venv venv

# 3. 가상환경 활성화
venv\Scripts\activate

# 4. 패키지 설치
pip install -r requirements.txt

# 5. 앱 실행
streamlit run main.py

# 6. 종료 후 가상환경 비활성화 (선택)
deactivate
```

#### Mac/Linux

```bash
# 1. 프로젝트 폴더로 이동
cd study_fatigue_app

# 2. 가상환경 생성
python3 -m venv venv

# 3. 가상환경 활성화
source venv/bin/activate

# 4. 패키지 설치
pip install -r requirements.txt

# 5. 앱 실행
streamlit run main.py

# 6. 종료 후 가상환경 비활성화 (선택)
deactivate
```

#### 💡 가상환경 활성화 확인

가상환경이 활성화되면 터미널 프롬프트 앞에 `(venv)`가 표시됩니다:

```bash
(venv) C:\Users\YourName\study_fatigue_app>
```

### 방법 2: 일반 설치

가상환경 없이 바로 설치하는 방법입니다.

```bash
# Windows - 관리자 권한으로 실행 필요할 수 있음
pip install -r requirements.txt

# Mac/Linux
pip3 install -r requirements.txt

# 앱 실행
streamlit run main.py
```

### 방법 3: 사용자 경로에 설치

관리자 권한 없이 설치하는 방법입니다.

```bash
pip install --user -r requirements.txt
streamlit run main.py
```

### 🎉 실행 완료

브라우저가 자동으로 열리면서 앱이 실행됩니다!

일반적으로 `http://localhost:8501` 주소로 접속됩니다.

## ✨ 주요 기능

### 📊 대시보드
- 주요 통계 한눈에 보기
- 최근 기록 5개 표시
- 과목별 요약 정보

### ➕ 새 기록 추가
- 날짜, 과목, 피로도, 공부시간 입력
- 실시간 피로도 시각화
- 메모 작성 기능

### 📋 기록 히스토리
- 전체 기록 조회
- 과목/피로도별 필터링
- 다양한 정렬 옵션
- 개별 기록 삭제
- CSV/JSON 내보내기

### 📈 통계 분석
- **종합 통계**: 전체 데이터 요약
- **피로도 추이**: 시간에 따른 변화 그래프
- **과목별 분석**: 과목별 평균 피로도 및 시간 비율
- **시간 분석**: 공부 시간 분포 및 피로도 상관관계

## 🏗️ 모듈 설명

### Models (models/)
- `StudyLog`: 공부 기록 데이터 클래스
  - 데이터 검증 및 변환
  - 이모지/레이블 생성

### Utils (utils/)
- `DataManager`: 데이터 CRUD 작업
- `Statistics`: 통계 계산 로직
- `FileExporter`: CSV/JSON 내보내기
- `session`: 세션 상태 초기화

### UI (ui/)
- `header`: 공통 헤더 컴포넌트
- `sidebar`: 네비게이션 사이드바

### Pages (pages/)
- `dashboard`: 대시보드 페이지
- `add_record`: 기록 추가 페이지
- `history`: 히스토리 페이지
- `analytics`: 통계 분석 페이지

## 🎨 기술 스택

- **Python 3.8+**
- **Streamlit**: 웹 인터페이스
- **Pandas**: 데이터 처리
- **Plotly**: 인터랙티브 시각화
- **Dataclasses**: 데이터 모델링

## 💡 개발 특징

### 1. 모듈화된 구조
- 기능별로 모듈 분리
- 재사용 가능한 컴포넌트
- 유지보수 용이

### 2. 객체지향 설계
- 데이터 모델 클래스
- 유틸리티 클래스
- 명확한 책임 분리

### 3. 확장 가능성
- 새 페이지 추가 용이
- 통계 기능 확장 가능
- 데이터 저장 방식 변경 용이

## 📝 사용 예시

```python
# 새로운 통계 추가 (utils/statistics.py)
@staticmethod
def calculate_weekly_average(df: pd.DataFrame) -> float:
    # 주간 평균 계산 로직
    pass

# 새로운 페이지 추가 (pages/new_page.py)
def show():
    st.header("새 페이지")
    # 페이지 로직
    pass

# main.py에 라우팅 추가
elif selected_page == "새 페이지":
    new_page.show()
```

## 🔧 커스터마이징

### 피로도 레벨 수정
`models/study_log.py`의 `get_fatigue_emoji()` 메서드 수정

### 새 통계 지표 추가
`utils/statistics.py`에 새 메서드 추가

### UI 테마 변경
`.streamlit/config.toml` 파일 생성하여 테마 설정

## 🐛 문제 해결

### 가상환경 관련 문제

#### ❌ 'venv' is not recognized (Windows)
```bash
# Python이 PATH에 제대로 추가되지 않은 경우
# Python 전체 경로 사용
C:\Python312\python.exe -m venv venv
```

#### ❌ Permission denied (Mac/Linux)
```bash
# Python3 사용
python3 -m venv venv
```

#### ❌ 가상환경 활성화 안됨 (Windows PowerShell)
```bash
# 실행 정책 변경 필요 (관리자 권한)
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser

# 그 후 다시 활성화
venv\Scripts\Activate.ps1
```

#### ❌ 가상환경 삭제하고 다시 만들기
```bash
# Windows
rmdir /s venv
python -m venv venv

# Mac/Linux  
rm -rf venv
python3 -m venv venv
```

### 패키지 설치 오류

#### ❌ ERROR: Could not install packages due to an OSError
```bash
# 방법 1: 관리자 권한으로 CMD/터미널 실행
# 방법 2: 가상환경 사용 (권장)
# 방법 3: --user 옵션 사용
pip install --user -r requirements.txt
```

#### ❌ No module named 'streamlit'
```bash
# 가상환경이 활성화되었는지 확인
# 프롬프트에 (venv) 표시 확인
# 다시 패키지 설치
pip install -r requirements.txt
```

### 모듈 import 오류
```bash
# 프로젝트 루트 디렉토리에서 실행
cd study_fatigue_app
streamlit run main.py
```

## ❓ 자주 묻는 질문 (FAQ)

### Q1. 가상환경은 왜 사용하나요?
**A:** 가상환경을 사용하면:
- 프로젝트마다 독립된 패키지 환경 구성
- 패키지 버전 충돌 방지
- 시스템 Python 환경을 깨끗하게 유지
- 다른 프로젝트에 영향을 주지 않음

### Q2. 가상환경을 매번 활성화해야 하나요?
**A:** 네, 터미널을 새로 열 때마다 가상환경을 활성화해야 합니다.
```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### Q3. 가상환경 폴더를 Git에 커밋해야 하나요?
**A:** 아니요! `.gitignore`에 `venv/`를 추가하세요. 다른 사람은 `requirements.txt`로 동일한 환경을 구성할 수 있습니다.

### Q4. 여러 Python 버전이 있는데 어떻게 하나요?
**A:** 특정 버전을 지정해서 가상환경을 만드세요:
```bash
# Python 3.10 사용
py -3.10 -m venv venv  # Windows

# Python 3.11 사용
python3.11 -m venv venv  # Mac/Linux
```

### Q5. 가상환경 이름을 바꿀 수 있나요?
**A:** 네, `venv` 대신 원하는 이름을 사용할 수 있습니다:
```bash
python -m venv my_env
my_env\Scripts\activate  # Windows
```

### Q6. VS Code에서 가상환경을 사용하려면?
**A:** 
1. `Ctrl+Shift+P` → "Python: Select Interpreter" 선택
2. `.\venv\Scripts\python.exe` 선택 (Windows)
3. 또는 `./venv/bin/python` 선택 (Mac/Linux)
4. 새 터미널을 열면 자동으로 활성화됩니다

## 📄 라이선스

MIT License

## 🤝 기여

Pull Request를 환영합니다!

1. Fork
2. Feature Branch 생성 (`git checkout -b feature/AmazingFeature`)
3. Commit (`git commit -m 'Add some AmazingFeature'`)
4. Push (`git push origin feature/AmazingFeature`)
5. Pull Request 생성

## 📧 문의

이슈 탭에서 질문이나 버그 리포트를 남겨주세요!
