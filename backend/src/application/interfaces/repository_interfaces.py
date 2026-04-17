from abc import ABC, abstractmethod
from typing import List, Optional
from datetime import date
from src.domain.entities import TimeBlock, Activity

class ITimeBlockRepository(ABC):
    @abstractmethod
    def get_block_by_id(self, block_id: str) -> Optional[TimeBlock]:
        pass

    @abstractmethod
    def get_blocks_by_date(self,target_date: date) -> List[TimeBlock]:
        pass

    @abstractmethod
    def save_block(self, time_block: TimeBlock) -> None:
        pass

class IActivityRepository(ABC):
    @abstractmethod
    def get_all_activities(self) -> List[Activity]:
        pass

    @abstractmethod
    def save_activity(self, activity: Activity) -> None:
        pass