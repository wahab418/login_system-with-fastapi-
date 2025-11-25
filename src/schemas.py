from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

# User Schemas
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str = "user"

    model_config = {
        "from_attributes": True
    }

class UserOut(BaseModel):
    id: int  
    email: EmailStr
    username: str
    role: str 

    model_config = {
        "from_attributes": True
    }

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# Task Schemas
class TaskOut(BaseModel):
    id: int 
    title: str
    description: Optional[str] = None
    assigned_to_user_id: Optional[int] = None 
    assigned_to_role_id: Optional[int] = None 
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }
