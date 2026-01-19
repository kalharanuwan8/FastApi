from sqlalchemy import column, Integer, String, Boolean
from .database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = column(Integer, primary_key=True, index=True)
    title = column(String, index=True)
    description = column(String, index=True)
    completed = column(Boolean, default=False)