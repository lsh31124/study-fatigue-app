"""
새 기록 추가 페이지
"""
import streamlit as st
from datetime import date, datetime
from models import StudyLog
from utils import DataManager


def show():
    """새 기록 추가 페이지 표시"""
    st.header("➕ 새 기록 추가")
    
    with st.form("add_log_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            log_date = st.date_input(
                "📅 날짜",
                value=date.today(),
                help="공부한 날짜를 선택하세요"
            )
            
            subject = st.text_input(
                "📖 과목/내용",
                placeholder="예: 수학, 영어, 프로그래밍 등",
                help="공부한 과목이나 내용을 입력하세요"
            )
            
            duration = st.number_input(
                "⏰ 공부 시간 (시간)",
                min_value=0.0,
                max_value=24.0,
                value=1.0,
                step=0.5,
                help="공부한 시간을 입력하세요"
            )
        
        with col2:
            fatigue = st.slider(
                "🔋 피로도",
                min_value=1,
                max_value=10,
                value=5,
                help="1: 매우 좋음 ~ 10: 매우 피곤함"
            )
            
            # 피로도 시각화
            fatigue_emojis = {
                1: "😊", 2: "😊", 3: "🙂", 4: "🙂",
                5: "😐", 6: "😐", 7: "😓", 8: "😓",
                9: "😫", 10: "😫"
            }
            fatigue_labels = {
                1: "매우 좋음", 2: "매우 좋음",
                3: "좋음", 4: "좋음",
                5: "보통", 6: "보통",
                7: "피곤함", 8: "피곤함",
                9: "매우 피곤함", 10: "매우 피곤함"
            }
            
            st.markdown(f"### {fatigue_emojis[fatigue]} {fatigue_labels[fatigue]}")
            
            # 피로도 색상 바
            if fatigue <= 3:
                color = "🟢"
            elif fatigue <= 6:
                color = "🟡"
            else:
                color = "🔴"
            st.markdown(f"피로도 레벨: {color * fatigue}")
        
        notes = st.text_area(
            "📝 메모 (선택사항)",
            placeholder="오늘의 학습 상태나 느낌을 자유롭게 기록해보세요",
            height=100,
            help="추가로 기록하고 싶은 내용을 작성하세요"
        )
        
        col1, col2 = st.columns(2)
        with col1:
            submitted = st.form_submit_button("💾 저장", use_container_width=True, type="primary")
        with col2:
            if st.form_submit_button("🔄 초기화", use_container_width=True):
                st.rerun()
        
        if submitted:
            if not subject:
                st.error("⚠️ 과목/내용을 입력해주세요!")
            else:
                # 새 로그 생성
                new_log = StudyLog(
                    date=log_date.strftime('%Y-%m-%d'),
                    subject=subject,
                    fatigue=fatigue,
                    duration=duration,
                    notes=notes,
                    timestamp=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                )
                
                # 데이터 저장
                DataManager.add_log(new_log)
                
                st.success("✅ 기록이 성공적으로 저장되었습니다!")
                st.balloons()
                
                # 저장된 내용 미리보기
                with st.expander("📋 저장된 내용 확인"):
                    st.write(f"**날짜:** {log_date.strftime('%Y-%m-%d')}")
                    st.write(f"**과목:** {subject}")
                    st.write(f"**피로도:** {fatigue}/10 {fatigue_emojis[fatigue]}")
                    st.write(f"**공부 시간:** {duration}시간")
                    if notes:
                        st.write(f"**메모:** {notes}")
    
    st.divider()
    
    # 빠른 입력 팁
    with st.expander("💡 빠른 입력 팁"):
        st.markdown("""
        - **Tab 키**로 입력 필드 간 이동할 수 있습니다
        - 피로도 슬라이더는 **방향키**로도 조절 가능합니다
        - 매일 같은 시간에 기록하는 습관을 들이면 좋습니다
        - 솔직한 피로도 기록이 정확한 분석의 핵심입니다
        """)
