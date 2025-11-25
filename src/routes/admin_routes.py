from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from src.database import get_db
from src.models.user import User
from src.permission import admin_required
from src.schemas import UserCreate, UserOut
from src.auth import hash_password

router = APIRouter(prefix="/admin", tags=["Admin"])

# --- Admin registration ---
@router.post("/register-admin", response_model=UserOut)
def register_admin(user: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(
        (User.email == user.email) | (User.username == user.username)
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email or username already registered")

    new_user = User(
        email=user.email,
        username=user.username,
        password_hash=hash_password(user.password),
        role="admin"
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# --- List all users (Admin only) ---
@router.get("/users-admin", response_model=list[UserOut])
def list_users(db: Session = Depends(get_db), _: User = Depends(admin_required)):
    users = db.query(User).filter(User.email.contains("@")).all()
    return users

# --- Update user (Admin only) ---
@router.put("/update-user/{user_id}", response_model=UserOut)
def update_user(
    user_id: int,
    username: str = Body(None),
    email: str = Body(None),
    role: str = Body(None),
    db: Session = Depends(get_db),
    _: User = Depends(admin_required)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if username:
        user.username = username
    if email:
        user.email = email
    if role:
        user.role = role

    db.commit()
    db.refresh(user)
    return user

# --- Delete user (Admin only) ---
@router.delete("/delete-user/{user_id}", status_code=204)
def delete_user(user_id: int, db: Session = Depends(get_db), _: User = Depends(admin_required)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"detail": "User deleted successfully"}
