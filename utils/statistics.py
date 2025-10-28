"""
통계 계산 유틸리티
"""
import pandas as pd
from typing import Dict, Any


class Statistics:
    """통계 계산 클래스"""
    
    @staticmethod
    def calculate_average_fatigue(df: pd.DataFrame) -> float:
        """평균 피로도 계산"""
        if df.empty:
            return 0.0
        return df['fatigue'].mean()
    
    @staticmethod
    def calculate_total_study_time(df: pd.DataFrame) -> float:
        """총 공부 시간 계산"""
        if df.empty:
            return 0.0
        return df['duration'].sum()
    
    @staticmethod
    def get_subject_statistics(df: pd.DataFrame) -> pd.DataFrame:
        """과목별 통계"""
        if df.empty:
            return pd.DataFrame()
        
        return df.groupby('subject').agg({
            'fatigue': 'mean',
            'duration': 'sum',
            'subject': 'count'
        }).rename(columns={
            'fatigue': 'avg_fatigue',
            'duration': 'total_duration',
            'subject': 'count'
        }).reset_index()
    
    @staticmethod
    def get_daily_statistics(df: pd.DataFrame) -> pd.DataFrame:
        """일별 통계"""
        if df.empty:
            return pd.DataFrame()
        
        return df.groupby('date').agg({
            'fatigue': 'mean',
            'duration': 'sum'
        }).reset_index()
    
    @staticmethod
    def get_summary_stats(df: pd.DataFrame) -> Dict[str, Any]:
        """요약 통계"""
        if df.empty:
            return {
                'total_logs': 0,
                'avg_fatigue': 0.0,
                'total_hours': 0.0,
                'most_studied_subject': None,
                'highest_fatigue_day': None,
                'lowest_fatigue_day': None
            }
        
        daily_stats = Statistics.get_daily_statistics(df)
        subject_stats = Statistics.get_subject_statistics(df)
        
        return {
            'total_logs': len(df),
            'avg_fatigue': Statistics.calculate_average_fatigue(df),
            'total_hours': Statistics.calculate_total_study_time(df),
            'most_studied_subject': subject_stats.loc[subject_stats['total_duration'].idxmax(), 'subject'] if not subject_stats.empty else None,
            'highest_fatigue_day': daily_stats.loc[daily_stats['fatigue'].idxmax(), 'date'] if not daily_stats.empty else None,
            'lowest_fatigue_day': daily_stats.loc[daily_stats['fatigue'].idxmin(), 'date'] if not daily_stats.empty else None
        }
