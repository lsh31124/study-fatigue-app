"""
사이드바 UI 컴포넌트
"""
import streamlit as st
from utils import DataManager, Statistics


def show() -> str:
    """사이드바 표시 및 선택된 페이지 반환"""
    with st.sidebar:
        st.header("📋 메뉴")
        
        # 페이지 선택
        page = st.radio(
            "페이지 선택",
            ["대시보드", "새 기록", "기록 히스토리", "통계 분석"],
            label_visibility="collapsed"
        )
        
        st.divider()
        
        # 요약 정보
        st.header("📊 요약")
        df = DataManager.get_dataframe()
        
        if not df.empty:
            stats = Statistics.get_summary_stats(df)
            st.metric("전체 기록", f"{stats['total_logs']}개")
            st.metric("평균 피로도", f"{stats['avg_fatigue']:.1f}/10")
            st.metric("총 공부 시간", f"{stats['total_hours']:.1f}시간")
            
            if stats['most_studied_subject']:
                st.info(f"🔥 가장 많이 공부한 과목: **{stats['most_studied_subject']}**")
        else:
            st.info("기록을 추가하면 요약 정보가 표시됩니다")
        
        st.divider()
        
        # 사용 팁
        with st.expander("💡 사용 팁"):
            st.markdown("""
            - 매일 공부 후 바로 기록하세요
            - 솔직한 피로도를 기록하세요
            - 통계를 확인하여 학습 패턴을 파악하세요
            """)
        
        return page
