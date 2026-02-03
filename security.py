from passlib.hash import argon2
from datetime import datetime, timedelta
import jwt
from fastapi import HTTPException, status

SECRET_KEY = "CHANGE_THIS_SECRET"
ALGORITHM = "HS256"

def hash_password(password: str):
    return argon2.hash(password)

def verify_password(password: str, hashed: str):
    return argon2.verify(password, hashed)

def create_jwt(data: dict, expires_minutes=30):
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(minutes=expires_minutes)
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decode_jwt(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token expired"
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
