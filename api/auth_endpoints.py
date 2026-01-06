# api/auth_endpoints.py
"""
Simple Authentication for Dashboard
Fixed user: itsara / it190825
No registration - single owner access
"""

from fastapi import APIRouter, Request, Response, HTTPException
from fastapi.responses import RedirectResponse, JSONResponse
from pydantic import BaseModel
import hashlib
import secrets
import logging
from datetime import datetime, timedelta

router = APIRouter()

# Fixed credentials (hashed for security)
OWNER_USERNAME = "itsara"
OWNER_PASSWORD_HASH = hashlib.sha256("it190825".encode()).hexdigest()

# Session storage (in-memory, simple for single-user)
active_sessions = {}
SESSION_TIMEOUT_HOURS = 24


class LoginRequest(BaseModel):
    username: str
    password: str


def verify_password(password: str) -> bool:
    """Verify password against stored hash"""
    return hashlib.sha256(password.encode()).hexdigest() == OWNER_PASSWORD_HASH


def create_session() -> str:
    """Create a new session token"""
    token = secrets.token_urlsafe(32)
    active_sessions[token] = {
        "created_at": datetime.now(),
        "expires_at": datetime.now() + timedelta(hours=SESSION_TIMEOUT_HOURS)
    }
    return token


def verify_session(token: str) -> bool:
    """Verify if session is valid"""
    if not token or token not in active_sessions:
        return False
    
    session = active_sessions[token]
    if datetime.now() > session["expires_at"]:
        # Session expired, remove it
        del active_sessions[token]
        return False
    
    return True


def get_session_token(request: Request) -> str:
    """Extract session token from cookie"""
    return request.cookies.get("dashboard_session", "")


@router.post("/auth/login")
async def login(login_data: LoginRequest, response: Response):
    """
    Login endpoint
    Returns session token on success
    """
    if login_data.username != OWNER_USERNAME:
        raise HTTPException(status_code=401, detail="ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง")
    
    if not verify_password(login_data.password):
        raise HTTPException(status_code=401, detail="ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง")
    
    # Create session
    session_token = create_session()
    
    # Set cookie
    response.set_cookie(
        key="dashboard_session",
        value=session_token,
        httponly=True,
        max_age=SESSION_TIMEOUT_HOURS * 3600,
        samesite="lax"
    )
    
    logging.info(f"✅ Login successful: {OWNER_USERNAME}")
    
    return {
        "success": True,
        "message": "เข้าสู่ระบบสำเร็จ",
        "username": OWNER_USERNAME
    }


@router.post("/auth/logout")
async def logout(request: Request, response: Response):
    """Logout and clear session"""
    token = get_session_token(request)
    
    if token and token in active_sessions:
        del active_sessions[token]
    
    response.delete_cookie("dashboard_session")
    
    return {"success": True, "message": "ออกจากระบบแล้ว"}


@router.get("/auth/check")
async def check_auth(request: Request):
    """Check if user is authenticated"""
    token = get_session_token(request)
    is_authenticated = verify_session(token)
    
    return {
        "authenticated": is_authenticated,
        "username": OWNER_USERNAME if is_authenticated else None
    }


@router.get("/auth/status")
async def auth_status(request: Request):
    """Get current auth status (for frontend)"""
    token = get_session_token(request)
    is_authenticated = verify_session(token)
    
    return {
        "authenticated": is_authenticated,
        "username": OWNER_USERNAME if is_authenticated else None,
        "sessions_active": len(active_sessions)
    }
