from typing import List, Optional
from datetime import date
from src.application.interfaces.repository_interfaces import ITimeBlockRepository
from src.domain.entities import TimeBlock

class InMemoryTimeBlockRepository(ITimeBlockRepository):
    def __init__(self):
        self._db = {}

    def get_block_by_id(self, block_id:str) -> Optional[TimeBlock]:
        return self._db.get(block_id)
    
    def get_blocks_by_date(self, target_date:date) -> List[TimeBlock]:
        matching_blocks = []
        for block in self._db.values:
            if block.start_time.date() == target_date:
                matching_blocks.append(block)
        return matching_blocks
    
    def save_block(self, time_block:TimeBlock):
        self._db[time_block.id] = time_block