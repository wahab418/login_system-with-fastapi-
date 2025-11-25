from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship
from src.database import Base

class Permission(Base):
    __tablename__ = 'permissions'

    id = Column(Integer, primary_key=True, autoincrement=True, unique=True, nullable=False)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(String(255), nullable=True)

    roles = relationship("Role", secondary="role_permission", back_populates="permissions")
