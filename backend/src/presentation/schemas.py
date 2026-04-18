from pydantic import BaseModel
from datetime import datetime

class TimeBlockRequest(BaseModel):
    start_time:datetime
    end_time:datetime
    is_fixed: bool = False
    label:str =""

class ActivityRequest(BaseModel):
    title:str
    duration_minutes: int
    color:str = "blue"