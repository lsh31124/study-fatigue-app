"""
공부 기록 데이터 모델
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class StudyLog:
    """공부 기록 데이터 클래스"""
    date: str
    subject: str
    fatigue: int
    duration: float
    notes: str
    timestamp: str
    id: Optional[int] = None
    
    def __post_init__(self):
        if self.id is None:
            self.id = int(datetime.now().timestamp() * 1000)
    
    def to_dict(self):
        """딕셔너리로 변환"""
        return {
            'id': self.id,
            'date': self.date,
            'subject': self.subject,
            'fatigue': self.fatigue,
            'duration': self.duration,
            'notes': self.notes,
            'timestamp': self.timestamp
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """딕셔너리에서 생성"""
        return cls(**data)
    
    def get_fatigue_emoji(self) -> str:
        """피로도에 따른 이모지 반환"""
        emojis = {
            1: "😊", 2: "😊", 
            3: "🙂", 4: "🙂",
            5: "😐", 6: "😐",
            7: "😓", 8: "😓",
            9: "😫", 10: "😫"
        }
        return emojis.get(self.fatigue, "😐")
    
    def get_fatigue_label(self) -> str:
        """피로도에 따른 레이블 반환"""
        labels = {
            1: "매우 좋음", 2: "매우 좋음",
            3: "좋음", 4: "좋음",
            5: "보통", 6: "보통",
            7: "피곤함", 8: "피곤함",
            9: "매우 피곤함", 10: "매우 피곤함"
        }
        return labels.get(self.fatigue, "보통")
