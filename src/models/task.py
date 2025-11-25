from sqlalchemy import Column, String, ForeignKey, Integer, DateTime
from datetime import datetime
from src.database import Base

class Task(Base):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True, autoincrement=True, unique=True, nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(String(500))

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # New fields
    assigned_to_user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    assigned_to_role_id = Column(Integer, nullable=True)
    status = Column(String(50), default="pending")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
