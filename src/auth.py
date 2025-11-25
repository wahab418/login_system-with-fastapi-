from passlib.context import CryptContext
from datetime import datetime, timedelta
import os
from jose import jwt, JWTError, ExpiredSignatureError
from dotenv import load_dotenv
from typing import Optional
from src.models.user import User
from src.utils.email_utils import send_reset_pin_email
import random

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", "change_me_to_long_random_string")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password[:72])

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict, expires_minutes: Optional[int] = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=(expires_minutes or ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def decode_access_token(token: str) -> Optional[dict]:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except ExpiredSignatureError:
        raise JWTError("Token has expired")
    except JWTError:
        return None

def create_reset_token() -> str:
    return f"{random.randint(100000, 999999)}"

def set_reset_pin(email: str, db) -> str:
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise ValueError("User not found")
    pin = create_reset_token()
    user.reset_code = pin
    db.commit()
    send_reset_pin_email(user.email, pin)
    return pin

def verify_reset_pin(email: str, pin: str, db) -> User:
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise ValueError("User not found")
    if user.reset_code is None or str(user.reset_code) != str(pin):
        raise ValueError("Invalid PIN")
    return user
