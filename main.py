from fastapi import FastAPI, HTTPException, Depends, Header
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
import sqlite3
import uuid
import time
from security import hash_password, verify_password, create_jwt, decode_jwt

app = FastAPI()
conn = sqlite3.connect("users.db", check_same_thread=False)
cursor = conn.cursor()

# ---------------- MODELS ---------------- #

class User(BaseModel):
    email: str
    password: str
    role: str = "user"

class Login(BaseModel):
    email: str
    password: str

# ---------------- AUTH HELPERS ---------------- #

def get_current_user(authorization: str = Header(...)):
    token = authorization.replace("Bearer ", "")
    payload = decode_jwt(token)
    return payload

def require_admin(user=Depends(get_current_user)):
    if user.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return user

# ---------------- ROUTES ---------------- #

@app.post("/api/signup")
def signup(user: User):
    hashed = hash_password(user.password)
    try:
        cursor.execute(
            "INSERT INTO users (email, password, role) VALUES (?, ?, ?)",
            (user.email, hashed, user.role)
        )
        conn.commit()
        return {"message": "User registered successfully"}
    except:
        raise HTTPException(status_code=400, detail="User already exists")

@app.post("/api/login")
def login(user: Login):
    cursor.execute("SELECT password, role FROM users WHERE email=?", (user.email,))
    record = cursor.fetchone()

    if not record or not verify_password(user.password, record[0]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_jwt({"sub": user.email, "role": record[1]})
    return {"access_token": token}

@app.get("/api/profile")
def profile(user=Depends(get_current_user)):
    return {
        "email": user["sub"],
        "role": user["role"]
    }

@app.get("/api/admin")
def admin_panel(user=Depends(require_admin)):
    return {"message": "Welcome Admin"}

@app.post("/api/reset-request")
def reset_request(email: str):
    cursor.execute("SELECT id FROM users WHERE email=?", (email,))
    if not cursor.fetchone():
        raise HTTPException(status_code=404, detail="User not found")

    token = str(uuid.uuid4())
    expires = int(time.time()) + 900  # 15 minutes

    cursor.execute(
        "INSERT INTO password_resets (token, email, expires_at) VALUES (?, ?, ?)",
        (token, email, expires)
    )
    conn.commit()

    # Demo purpose: print token
    return {"reset_token": token, "expires_in": "15 minutes"}

@app.post("/api/reset-password")
def reset_password(token: str, new_password: str):
    cursor.execute(
        "SELECT email, expires_at FROM password_resets WHERE token=?",
        (token,)
    )
    record = cursor.fetchone()

    if not record:
        raise HTTPException(status_code=400, detail="Invalid token")

    email, expires = record
    if time.time() > expires:
        raise HTTPException(status_code=400, detail="Token expired")

    hashed = hash_password(new_password)

    cursor.execute(
        "UPDATE users SET password=? WHERE email=?",
        (hashed, email)
    )
    cursor.execute(
        "DELETE FROM password_resets WHERE token=?",
        (token,)
    )
    conn.commit()

    return {"message": "Password reset successful"}

app.mount("/", StaticFiles(directory="static", html=True), name="static")
