"""
데이터 관리 유틸리티
"""
import streamlit as st
import pandas as pd
from typing import List, Optional
from models import StudyLog


class DataManager:
    """공부 기록 데이터 관리 클래스"""
    
    @staticmethod
    def add_log(log: StudyLog) -> None:
        """새 기록 추가"""
        if 'logs' not in st.session_state:
            st.session_state.logs = []
        st.session_state.logs.append(log.to_dict())
    
    @staticmethod
    def get_logs() -> List[dict]:
        """모든 기록 가져오기"""
        if 'logs' not in st.session_state:
            st.session_state.logs = []
        return st.session_state.logs
    
    @staticmethod
    def get_log_by_id(log_id: int) -> Optional[dict]:
        """ID로 기록 찾기"""
        logs = DataManager.get_logs()
        for log in logs:
            if log['id'] == log_id:
                return log
        return None
    
    @staticmethod
    def delete_log(log_id: int) -> bool:
        """기록 삭제"""
        logs = DataManager.get_logs()
        original_length = len(logs)
        st.session_state.logs = [log for log in logs if log['id'] != log_id]
        return len(st.session_state.logs) < original_length
    
    @staticmethod
    def clear_all_logs() -> None:
        """모든 기록 삭제"""
        st.session_state.logs = []
    
    @staticmethod
    def get_dataframe() -> pd.DataFrame:
        """DataFrame 형식으로 반환"""
        logs = DataManager.get_logs()
        if not logs:
            return pd.DataFrame()
        return pd.DataFrame(logs)
    
    @staticmethod
    def get_sorted_logs(ascending: bool = False) -> List[dict]:
        """날짜순으로 정렬된 기록 반환"""
        logs = DataManager.get_logs()
        return sorted(logs, key=lambda x: x['date'], reverse=not ascending)
