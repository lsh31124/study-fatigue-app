"""
파일 내보내기 유틸리티
"""
import json
import pandas as pd
from datetime import datetime


class FileExporter:
    """파일 내보내기 클래스"""
    
    @staticmethod
    def export_to_csv(df: pd.DataFrame) -> str:
        """CSV로 내보내기"""
        return df.to_csv(index=False, encoding='utf-8-sig')
    
    @staticmethod
    def export_to_json(logs: list) -> str:
        """JSON으로 내보내기"""
        return json.dumps(logs, ensure_ascii=False, indent=2)
    
    @staticmethod
    def get_filename(extension: str) -> str:
        """파일명 생성"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        return f"study_log_{timestamp}.{extension}"
