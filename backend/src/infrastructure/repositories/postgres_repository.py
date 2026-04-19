from typing import List, Optional
from sqlalchemy.orm import Session
from src.application.interfaces.repository_interfaces import ITimeBlockRepository
from src.domain.entities import TimeBlock, Activity
from src.infrastructure.models import TimeBlockModel, ActivityModel

class PostgresTimeBlockRepository(ITimeBlockRepository):
    def __init__(self, db_session: Session):
        self.db = db_session

    def save_block(self, time_block: TimeBlock) -> None:
        db_block = self.db.query(TimeBlockModel).filter(TimeBlockModel.id == time_block.id).first()
        
        if not db_block:
            db_block = TimeBlockModel(id=time_block.id)
            self.db.add(db_block)

        db_block.day_of_week = time_block.day_of_week
        db_block.start_time = time_block.start_time
        db_block.end_time = time_block.end_time
        db_block.is_fixed = time_block.is_fixed
        db_block.label = time_block.label
        db_block.activity_id = time_block.assigned_activity.id if time_block.assigned_activity else None

        self.db.commit()