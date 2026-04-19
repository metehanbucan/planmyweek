from sqlalchemy import Column, String, Integer, Boolean, Time, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class ActivityModel(Base):
    __tablename__ = "activities"
    
    id = Column(String, primary_key=True)
    title = Column(String, nullable=False)
    color = Column(String, default="blue")

class TimeBlockModel(Base):
    __tablename__ = "time_blocks"
    
    id = Column(String, primary_key=True)
    day_of_week = Column(Integer, nullable=False) # 0-6 arası
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    is_fixed = Column(Boolean, default=False)
    label = Column(String)
    activity_id = Column(String, ForeignKey("activities.id"), nullable=True)
    activity = relationship("ActivityModel")