# ═══════════════════════════════════════════════════════════════
# FOMS - نموذج المستخدم
# User Model
# ═══════════════════════════════════════════════════════════════

from sqlalchemy import Column, Integer, String, Boolean, Enum, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.database import Base
import enum


class UserRole(str, enum.Enum):
    """ أدوار المستخدمين
    User Roles"""
    ADMIN = "admin"
    MANAGER = "manager"
    OPERATOR = "operator"
    MAINTENANCE = "maintenance"


class User(Base):
    """نموذج المستخدم
    User Model"""
    
    __tablename__ = "users"
    
    # ─────────────────────────────────────────────────────────
    # الأعمدة / Columns
    # ─────────────────────────────────────────────────────────
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=True)
    password_hash = Column(String(255), nullable=False)
    first_name = Column(String(50), default="")
    last_name = Column(String(50), default="")
    role = Column(Enum(UserRole), default=UserRole.OPERATOR)
    department = Column(String(100), default="")
    position = Column(String(100), default="")
    branch_id = Column(Integer, nullable=True)
    is_active = Column(Boolean, default=True)
    language = Column(String(10), default="ar")  # العربية كافتراضي
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # ─────────────────────────────────────────────────────────
    # العلاقات / Relationships
    # ─────────────────────────────────────────────────────────
    #production_logs = relationship("ProductionLog", back_populates="operator")
    
    def __repr__(self):
        return f"<User {self.username}>"
    
    @property
    def full_name(self) -> str:
        """الاسم الكامل
        Full Name"""
        return f"{self.first_name} {self.last_name}".strip() or self.username