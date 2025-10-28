"""
통계 분석 페이지
"""
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from utils import DataManager, Statistics


def show():
    """통계 분석 페이지 표시"""
    st.header("📈 통계 분석")
    
    df = DataManager.get_dataframe()
    
    if df.empty:
        st.info("📝 아직 기록이 없습니다. 데이터가 쌓이면 통계를 확인할 수 있습니다!")
        return
    
    # 탭으로 구분
    tab1, tab2, tab3, tab4 = st.tabs(["📊 종합 통계", "📉 피로도 추이", "📚 과목별 분석", "⏰ 시간 분석"])
    
    with tab1:
        show_summary_stats(df)
    
    with tab2:
        show_fatigue_trends(df)
    
    with tab3:
        show_subject_analysis(df)
    
    with tab4:
        show_time_analysis(df)


def show_summary_stats(df):
    """종합 통계 표시"""
    st.subheader("📊 종합 통계")
    
    stats = Statistics.get_summary_stats(df)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("📚 전체 기록 수", f"{stats['total_logs']}개")
        st.metric("⏰ 총 공부 시간", f"{stats['total_hours']:.1f}시간")
    
    with col2:
        st.metric("🔋 평균 피로도", f"{stats['avg_fatigue']:.1f}/10")
        if stats['total_logs'] > 0:
            avg_duration = stats['total_hours'] / stats['total_logs']
            st.metric("⌛ 평균 공부 시간", f"{avg_duration:.1f}시간/회")
    
    with col3:
        if stats['most_studied_subject']:
            st.info(f"**가장 많이 공부한 과목**\n\n🎯 {stats['most_studied_subject']}")
        
        if stats['lowest_fatigue_day']:
            st.success(f"**컨디션 최고의 날**\n\n😊 {stats['lowest_fatigue_day']}")
    
    st.divider()
    
    # 피로도 분포
    st.subheader("🔋 피로도 분포")
    
    fatigue_counts = df['fatigue'].value_counts().sort_index()
    
    fig = go.Figure(data=[
        go.Bar(
            x=fatigue_counts.index,
            y=fatigue_counts.values,
            marker_color=['#10b981' if x <= 4 else '#eab308' if x <= 6 else '#ef4444' for x in fatigue_counts.index]
        )
    ])
    
    fig.update_layout(
        title='피로도 레벨별 기록 횟수',
        xaxis_title='피로도',
        yaxis_title='횟수',
        showlegend=False
    )
    
    st.plotly_chart(fig, use_container_width=True)


def show_fatigue_trends(df):
    """피로도 추이 표시"""
    st.subheader("📉 날짜별 피로도 추이")
    
    df_sorted = df.sort_values('date')
    
    # 라인 차트
    fig = px.line(
        df_sorted,
        x='date',
        y='fatigue',
        markers=True,
        title='시간에 따른 피로도 변화',
        labels={'date': '날짜', 'fatigue': '피로도'}
    )
    
    fig.add_hline(y=df['fatigue'].mean(), line_dash="dash", 
                  line_color="red", annotation_text="평균")
    
    fig.update_traces(line_color='#6366f1', marker_size=8)
    fig.update_layout(yaxis_range=[0, 11])
    
    st.plotly_chart(fig, use_container_width=True)
    
    # 일별 통계
    st.subheader("📅 일별 통계")
    
    daily_stats = Statistics.get_daily_statistics(df)
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=daily_stats['date'],
        y=daily_stats['duration'],
        name='공부 시간',
        marker_color='#10b981'
    ))
    
    fig.update_layout(
        title='날짜별 공부 시간',
        xaxis_title='날짜',
        yaxis_title='시간',
        showlegend=True
    )
    
    st.plotly_chart(fig, use_container_width=True)


def show_subject_analysis(df):
    """과목별 분석 표시"""
    st.subheader("📚 과목별 분석")
    
    subject_stats = Statistics.get_subject_statistics(df)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # 과목별 평균 피로도
        fig = px.bar(
            subject_stats,
            x='subject',
            y='avg_fatigue',
            title='과목별 평균 피로도',
            labels={'subject': '과목', 'avg_fatigue': '평균 피로도'},
            color='avg_fatigue',
            color_continuous_scale='RdYlGn_r'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # 과목별 공부 시간
        fig = px.pie(
            subject_stats,
            values='total_duration',
            names='subject',
            title='과목별 공부 시간 비율'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # 과목별 상세 테이블
    st.subheader("📋 과목별 상세 정보")
    
    display_df = subject_stats.copy()
    display_df.columns = ['과목', '평균 피로도', '총 공부 시간', '기록 수']
    display_df['평균 피로도'] = display_df['평균 피로도'].round(1)
    display_df['총 공부 시간'] = display_df['총 공부 시간'].round(1)
    
    st.dataframe(
        display_df,
        hide_index=True,
        use_container_width=True
    )


def show_time_analysis(df):
    """시간 분석 표시"""
    st.subheader("⏰ 공부 시간 분석")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # 공부 시간 분포
        fig = px.histogram(
            df,
            x='duration',
            nbins=20,
            title='공부 시간 분포',
            labels={'duration': '공부 시간 (시간)', 'count': '빈도'},
            color_discrete_sequence=['#6366f1']
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # 피로도와 공부 시간의 관계
        fig = px.scatter(
            df,
            x='duration',
            y='fatigue',
            title='공부 시간과 피로도의 관계',
            labels={'duration': '공부 시간', 'fatigue': '피로도'},
            trendline="ols",
            color='fatigue',
            color_continuous_scale='RdYlGn_r'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # 인사이트
    st.subheader("💡 인사이트")
    
    avg_duration = df['duration'].mean()
    avg_fatigue = df['fatigue'].mean()
    
    # 피로도와 시간의 상관관계
    correlation = df['duration'].corr(df['fatigue'])
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info(f"""
        **평균 공부 시간**
        
        한 번에 평균 {avg_duration:.1f}시간 공부하고 있습니다.
        """)
        
        if avg_duration > 3:
            st.warning("💡 3시간 이상 집중하면 피로도가 높아질 수 있습니다. 적절한 휴식을 취하세요!")
    
    with col2:
        st.info(f"""
        **피로도-시간 상관관계**
        
        상관계수: {correlation:.2f}
        """)
        
        if correlation > 0.5:
            st.warning("💡 공부 시간이 길어질수록 피로도가 높아집니다. 효율적인 시간 관리가 필요합니다!")
        elif correlation < 0:
            st.success("💡 공부 시간과 관계없이 좋은 컨디션을 유지하고 있습니다! 👍")
