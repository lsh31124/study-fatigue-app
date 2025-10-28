"""
공부 피로도 로그 앱 - 메인 실행 파일
"""
import streamlit as st
from ui import header, sidebar
from pages import dashboard, add_record, history, analytics
from utils.session import init_session_state

# 페이지 설정
st.set_page_config(
    page_title="공부 피로도 로그",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 세션 상태 초기화
init_session_state()

# 헤더
header.show()

# 사이드바
selected_page = sidebar.show()

# 페이지 라우팅
if selected_page == "대시보드":
    dashboard.show()
elif selected_page == "새 기록":
    add_record.show()
elif selected_page == "기록 히스토리":
    history.show()
elif selected_page == "통계 분석":
    analytics.show()
