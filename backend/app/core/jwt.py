# ═══════════════════════════════════════════════════════════════
# FOMS - نظام المصادقة JWT
# JWT Authentication System
# ═══════════════════════════════════════════════════════════════

from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from app.core.config import settings


# ═══════════════════════════════════════════════════════════════
# الثوابت
# Constants
# ═══════════════════════════════════════════════════════════════

ALGORITHM = "HS256"


# ═══════════════════════════════════════════════════════════════
# دوال JWT
# JWT Functions
# ═══════════════════════════════════════════════════════════════

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """إنشاء رمز وصول JWT
    Create JWT access token
    
    Args:
        data: البيانات المراد تضمينها في الرمز
        expires_delta: مدة انتهاء الصلاحية (اختياري)
    
    Returns:
        str: رمز JWT
    """
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=ALGORITHM
    )
    
    return encoded_jwt


def verify_token(token: str) -> Optional[dict]:
    """التحقق من صحة رمز JWT
    Verify JWT token
    
    Args:
        token: رمز JWT
    
    Returns:
        dict: البيانات المستخرجة أو None إذا كان غير صالح
    """
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        return payload
    except JWTError:
        return None


def decode_token(token: str) -> Optional[dict]:
    """فك تشفير رمز JWT
    Decode JWT token (without verification)
    
    Args:
        token: رمز JWT
    
    Returns:
        dict: البيانات المستخرجة أو None
    """
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[ALGORITHM],
            options={"verify_signature": False}
        )
        return payload
    except JWTError:
        return None