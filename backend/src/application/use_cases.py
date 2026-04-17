from src.domain.entities import Activity
from src.application.interfaces.repository_interfaces import ITimeBlockRepository

class AssignActivityUseCase:
    def __init__(self, time_block_repo: ITimeBlockRepository):
        self.time_block_repo = time_block_repo

    def execute(self, block_id: str, activity: Activity) -> None:
        block = self.time_block_repo.get_block_by_id(block_id)
        if not block:
            raise ValueError(f"Time block with ID {block_id} not found")
        block.assign_activity(activity)
        self.time_block_repo.save_block(block)