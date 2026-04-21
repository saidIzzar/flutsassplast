# ═══════════════════════════════════════════════════════════════
# FOMS - مخططات المصادقة
# Auth Schemas
# ═══════════════════════════════════════════════════════════════

from pydantic import BaseModel, Field
from typing import Optional


class LoginRequest(BaseModel):
    """طلب تسجيل الدخول
    Login Request"""
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=4)


class TokenResponse(BaseModel):
    """استجابة الرمز
    Token Response"""
    access_token: str
    token_type: str = "bearer"
    user: Optional["UserResponse"] = None


class UserCreate(BaseModel):
    """إنشاء مستخدم
    User Create"""
    username: str = Field(..., min_length=3, max_length=50)
    email: Optional[str] = None
    password: str = Field(..., min_length=6)
    first_name: str = ""
    last_name: str = ""
    role: str = "operator"


class UserResponse(BaseModel):
    """استجابة المستخدم
    User Response"""
    id: int
    username: str
    email: Optional[str] = None
    first_name: str
    last_name: str
    role: str
    department: str
    position: str
    language: str
    is_active: bool
    
    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    """تحديث المستخدم
    User Update"""
    email: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: Optional[str] = None
    department: Optional[str] = None
    position: Optional[str] = None
    language: Optional[str] = None
    is_active: Optional[bool] = None


# Update forward references
TokenResponse.model_rebuild()