"""
세션 상태 관리 유틸리티
"""
import streamlit as st


def init_session_state():
    """세션 상태 초기화"""
    if 'logs' not in st.session_state:
        st.session_state.logs = []
    
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "대시보드"
    
    if 'confirm_delete' not in st.session_state:
        st.session_state.confirm_delete = False
