from sqlalchemy import Column, String, Boolean, TIMESTAMP, Integer
from sqlalchemy.orm import relationship
from src.database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True) 

    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), default="user")

    email_verified = Column(Boolean, default=False)
    last_login_at = Column(TIMESTAMP)
    login_count = Column(Integer, default=0)
    reset_code = Column(String(6))

    created_at = Column(TIMESTAMP, nullable=False, default=datetime.utcnow)
    updated_at = Column(TIMESTAMP, default=datetime.utcnow, onupdate=datetime.utcnow)

    roles = relationship("Role", secondary="user_role", back_populates="users")
