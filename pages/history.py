"""
기록 히스토리 페이지
"""
import streamlit as st
from utils import DataManager, FileExporter


def show():
    """기록 히스토리 페이지 표시"""
    st.header("📋 기록 히스토리")
    
    logs = DataManager.get_sorted_logs()
    
    if not logs:
        st.info("📝 아직 기록이 없습니다. '새 기록' 메뉴에서 첫 기록을 추가해보세요!")
        return
    
    # 필터 옵션
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # 과목 필터
        df = DataManager.get_dataframe()
        subjects = ["전체"] + sorted(df['subject'].unique().tolist())
        selected_subject = st.selectbox("📚 과목 필터", subjects)
    
    with col2:
        # 피로도 필터
        fatigue_options = ["전체", "좋음 (1-4)", "보통 (5-6)", "피곤함 (7-10)"]
        selected_fatigue = st.selectbox("🔋 피로도 필터", fatigue_options)
    
    with col3:
        # 정렬 옵션
        sort_option = st.selectbox("🔄 정렬", ["최신순", "오래된순", "피로도 높은순", "피로도 낮은순"])
    
    st.divider()
    
    # 필터링
    filtered_logs = logs.copy()
    
    if selected_subject != "전체":
        filtered_logs = [log for log in filtered_logs if log['subject'] == selected_subject]
    
    if selected_fatigue != "전체":
        if selected_fatigue == "좋음 (1-4)":
            filtered_logs = [log for log in filtered_logs if 1 <= log['fatigue'] <= 4]
        elif selected_fatigue == "보통 (5-6)":
            filtered_logs = [log for log in filtered_logs if 5 <= log['fatigue'] <= 6]
        elif selected_fatigue == "피곤함 (7-10)":
            filtered_logs = [log for log in filtered_logs if 7 <= log['fatigue'] <= 10]
    
    # 정렬
    if sort_option == "최신순":
        filtered_logs = sorted(filtered_logs, key=lambda x: x['date'], reverse=True)
    elif sort_option == "오래된순":
        filtered_logs = sorted(filtered_logs, key=lambda x: x['date'])
    elif sort_option == "피로도 높은순":
        filtered_logs = sorted(filtered_logs, key=lambda x: x['fatigue'], reverse=True)
    elif sort_option == "피로도 낮은순":
        filtered_logs = sorted(filtered_logs, key=lambda x: x['fatigue'])
    
    # 결과 표시
    st.write(f"**총 {len(filtered_logs)}개의 기록**")
    st.divider()
    
    # 기록 카드
    fatigue_emojis = {
        1: "😊", 2: "😊", 3: "🙂", 4: "🙂",
        5: "😐", 6: "😐", 7: "😓", 8: "😓",
        9: "😫", 10: "😫"
    }
    
    for log in filtered_logs:
        with st.container():
            col1, col2, col3 = st.columns([3, 1, 1])
            
            with col1:
                st.markdown(f"### {fatigue_emojis[log['fatigue']]} {log['subject']}")
                st.markdown(f"**날짜:** {log['date']}")
                if log['notes']:
                    st.markdown(f"💭 _{log['notes']}_")
            
            with col2:
                st.markdown("**피로도**")
                st.markdown(f"### {log['fatigue']}/10")
                st.markdown("**공부 시간**")
                st.markdown(f"### {log['duration']}h")
            
            with col3:
                st.markdown("<br>", unsafe_allow_html=True)
                if st.button("🗑️ 삭제", key=f"del_{log['id']}", use_container_width=True):
                    if DataManager.delete_log(log['id']):
                        st.success("✅ 삭제되었습니다!")
                        st.rerun()
            
            st.divider()
    
    # 데이터 관리
    st.subheader("💾 데이터 관리")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # CSV 다운로드
        df = DataManager.get_dataframe()
        if not df.empty:
            csv = FileExporter.export_to_csv(df)
            st.download_button(
                label="📥 CSV 다운로드",
                data=csv,
                file_name=FileExporter.get_filename('csv'),
                mime="text/csv",
                use_container_width=True
            )
    
    with col2:
        # JSON 다운로드
        if logs:
            json_data = FileExporter.export_to_json(logs)
            st.download_button(
                label="📥 JSON 다운로드",
                data=json_data,
                file_name=FileExporter.get_filename('json'),
                mime="application/json",
                use_container_width=True
            )
    
    with col3:
        # 전체 삭제
        if st.button("🗑️ 전체 삭제", use_container_width=True, type="secondary"):
            if 'confirm_delete' not in st.session_state:
                st.session_state.confirm_delete = False
            
            if not st.session_state.confirm_delete:
                st.session_state.confirm_delete = True
                st.warning("⚠️ 다시 클릭하면 모든 기록이 삭제됩니다!")
            else:
                DataManager.clear_all_logs()
                st.session_state.confirm_delete = False
                st.success("✅ 모든 기록이 삭제되었습니다!")
                st.rerun()
