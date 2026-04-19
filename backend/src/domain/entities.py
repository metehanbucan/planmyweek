from datetime import time
import uuid

class Activity:
    def __init__(self, title: str, color: str = "blue"):
        self.id = str(uuid.uuid4())
        self.title = title
        self.color = color

    def __repr__(self):
        return f"<Activity: {self.title} ({self.duration_minutes} min)>"

class TimeBlock:
    def __init__(self, day_of_week: int, start_time: time, end_time: time, is_fixed: bool = False, label: str = "", id: str = None):
        self.id = id if id else str(uuid.uuid4())
        self.day_of_week = day_of_week
        self.start_time = start_time
        self.end_time = end_time
        self.is_fixed = is_fixed 
        self.label = label
        self.assigned_activity: Activity | None = None

    def assign_activity(self, activity: Activity):
        if self.is_fixed:
            raise ValueError(f"Time block '{self.label}' is fixed!")
        self.assigned_activity = activity

    def remove_activity(self):
        if self.is_fixed:
            raise ValueError("Cannot remove activity from a fixed time block.")
        self.assigned_activity = None

    def __repr__(self):
        status = self.assigned_activity.title if self.assigned_activity else "EMPTY"
        return f"<TimeBlock {self.start_time.strftime('%H:%M')}-{self.end_time.strftime('%H:%M')} | {status}>"