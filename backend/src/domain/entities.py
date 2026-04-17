from datetime import datetime
import uuid

class Activity:
    def __init__(self, title: str, duration_minutes: int, color: str = "blue"):
        self.id = str(uuid.uuid4())
        self.title = title
        self.duration_minutes = duration_minutes
        self.color = color

    def __repr__(self):
        return f"<Activity: {self.title} ({self.duration_minutes} min)>"

class TimeBlock:
    def __init__(self, start_time: datetime, end_time: datetime, is_fixed: bool = False, label: str = ""):
        self.id = str(uuid.uuid4())
        self.start_time = start_time
        self.end_time = end_time
        self.is_fixed = is_fixed 
        self.label = label
        self.assigned_activity: Activity | None = None

    @property
    def duration_minutes(self) -> int:
        """Calculates the total duration of the block in minutes."""
        time_diff = self.end_time - self.start_time
        return int(time_diff.total_seconds() / 60)

    def assign_activity(self, activity: Activity):
        if self.is_fixed:
            raise ValueError(f"Time block '{self.label}' is fixed and cannot be modified.")
        
        if activity.duration_minutes > self.duration_minutes:
            raise ValueError(
                f"Insufficient time. Activity requires {activity.duration_minutes} mins, "
                f"but the block only has {self.duration_minutes} mins available."
            )
        
        self.assigned_activity = activity

    def remove_activity(self):
        if self.is_fixed:
            raise ValueError("Cannot remove activity from a fixed time block.")
        self.assigned_activity = None

    def __repr__(self):
        status = self.assigned_activity.title if self.assigned_activity else "EMPTY"
        return f"<TimeBlock {self.start_time.strftime('%H:%M')}-{self.end_time.strftime('%H:%M')} | {status}>"