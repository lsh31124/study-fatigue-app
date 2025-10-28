"""
대시보드 페이지
"""
import streamlit as st
from utils import DataManager, Statistics


def show():
    """대시보드 페이지 표시"""
    st.header("📊 대시보드")
    
    df = DataManager.get_dataframe()
    
    if df.empty:
        st.info("📝 아직 기록이 없습니다. '새 기록' 메뉴에서 첫 기록을 추가해보세요!")
        return
    
    # 주요 통계
    col1, col2, col3, col4 = st.columns(4)
    
    avg_fatigue = Statistics.calculate_average_fatigue(df)
    total_hours = Statistics.calculate_total_study_time(df)
    total_logs = len(df)
    
    # 최근 기록
    recent_log = df.iloc[-1] if not df.empty else None
    
    with col1:
        st.metric(
            label="🔋 평균 피로도",
            value=f"{avg_fatigue:.1f}/10",
            delta=f"{recent_log['fatigue'] - avg_fatigue:.1f}" if recent_log is not None else None
        )
    
    with col2:
        st.metric(
            label="⏰ 총 공부 시간",
            value=f"{total_hours:.1f}시간"
        )
    
    with col3:
        st.metric(
            label="📚 기록 수",
            value=f"{total_logs}개"
        )
    
    with col4:
        if recent_log is not None:
            st.metric(
                label="📅 최근 피로도",
                value=f"{recent_log['fatigue']}/10"
            )
    
    st.divider()
    
    # 최근 기록들
    st.subheader("📋 최근 기록 (최근 5개)")
    
    recent_logs = DataManager.get_sorted_logs()[:5]
    
    for log in recent_logs:
        with st.container():
            col1, col2 = st.columns([3, 1])
            
            fatigue_emoji = {
                1: "😊", 2: "😊", 3: "🙂", 4: "🙂",
                5: "😐", 6: "😐", 7: "😓", 8: "😓",
                9: "😫", 10: "😫"
            }.get(log['fatigue'], "😐")
            
            with col1:
                st.markdown(f"### {fatigue_emoji} {log['subject']}")
                st.markdown(f"**날짜:** {log['date']} | **시간:** {log['duration']}시간")
                if log['notes']:
                    st.caption(f"💭 {log['notes']}")
            
            with col2:
                st.markdown(f"**피로도**")
                st.markdown(f"### {log['fatigue']}/10")
            
            st.divider()
    
    # 과목별 요약
    st.subheader("📚 과목별 요약")
    
    subject_stats = Statistics.get_subject_statistics(df)
    
    if not subject_stats.empty:
        for _, row in subject_stats.iterrows():
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(row['subject'], f"{row['count']}회")
            with col2:
                st.metric("평균 피로도", f"{row['avg_fatigue']:.1f}/10")
            with col3:
                st.metric("총 시간", f"{row['total_duration']:.1f}시간")
        
        st.divider()
