from fastapi import FastAPI, HTTPException
from src.domain.entities import Activity, TimeBlock
from src.infrastructure.repositories.in_memory_repository import InMemoryTimeBlockRepository
from src.application.use_cases import AssignActivityUseCase
from src.presentation.schemas import ActivityRequest, TimeBlockRequest


app = FastAPI(title="Plan My Week API")

time_block_repo = InMemoryTimeBlockRepository()
assign_activity_use_case = AssignActivityUseCase(time_block_repo)

@app.post("/api/time-blocks", status_code=201)
def create_time_block(request: TimeBlockRequest):
    block = TimeBlock(
        day_of_week=request.day_of_week,
        start_time=request.start_time,
        end_time=request.end_time,
        is_fixed=request.is_fixed,
        label=request.label
    )
    time_block_repo.save_block(block)
    return {"message": "Time block created successfully", "id": block.id}

@app.post("/api/time-blocks/{block_id}/assign-activity")
def assign_activity_to_block(block_id: str, request: ActivityRequest):
    activity = Activity(
        title=request.title,
        duration_minutes=request.duration_minutes,
        color=request.color
    )
    try:
        assign_activity_use_case.execute(block_id, activity)
        return {"message": f"Activity '{activity.title}' assigned successfully!"}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))