from fastapi import APIRouter, Depends, HTTPException, status, Body, BackgroundTasks
from sqlalchemy.orm import Session
from fastapi.security import HTTPBearer
from src.auth import hash_password, verify_password, create_access_token, send_reset_pin_email, verify_reset_pin, set_reset_pin
from src.database import get_db
from src.schemas import UserCreate, UserOut, UserLogin, TokenResponse
from src.models.user import User
from datetime import datetime

router = APIRouter(prefix="/auth", tags=["USER"])
bearer_scheme = HTTPBearer()

@router.post("/register", response_model=UserOut)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter((User.email == user.email) | (User.username == user.username)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email or username already registered")
    hashed_password = hash_password(user.password)
    new_user = User(email=user.email, username=user.username, password_hash=hashed_password, role="user")
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post("/login", response_model=TokenResponse)
def login_user(user: UserLogin, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or not verify_password(user.password, db_user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

    if db_user.email_verified and background_tasks:  # FIX: Boolean check
        pin = set_reset_pin(db_user.email, db)
        background_tasks.add_task(send_reset_pin_email, db_user.email, pin)
    db_user.last_login_at = datetime.utcnow()
    db_user.login_count = (db_user.login_count or 0) + 1
    db.commit()
    db.refresh(db_user)
    access_token = create_access_token({"sub": str(db_user.id)})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/forgot-password")
def forgot_password(email: str = Body(...), background_tasks: BackgroundTasks = None, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    pin = set_reset_pin(email, db)
    if background_tasks:
        background_tasks.add_task(send_reset_pin_email, user.email, pin)
    return {"message": "Reset PIN sent to your email"}

@router.post("/reset-password")
def reset_password(email: str = Body(...), pin: str = Body(...), new_password: str = Body(...), db: Session = Depends(get_db)):
    user = verify_reset_pin(email, pin, db)
    user.password_hash = hash_password(new_password)
    user.reset_code = None
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"message": "Password reset successfully"}

print("auth_routes...............")
