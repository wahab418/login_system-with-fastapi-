from fastapi import APIRouter, Depends, HTTPException, status
from src.schemas import UserOut
from sqlalchemy.orm import Session
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from src.database import get_db
from src.models.user import User
from src.auth import decode_access_token
from uuid import UUID


bearer_scheme = HTTPBearer()

router = APIRouter(prefix="/user", tags=["User"])

@router.get("/")
def home():
    return {"message": "database ready!"}

print("user_routes................")